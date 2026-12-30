import secrets
import hashlib
from datetime import datetime, timezone

from uuid import UUID
from http import HTTPStatus

from fastapi import HTTPException, Depends
from fastapi.security import APIKeyHeader

from sqlalchemy import select, or_
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import SessionDep
from app.modules.api_key.model import ApiKey, Scope

api_key_header = APIKeyHeader(name='X-API-Key')


def generate_api_key() -> tuple[str, str]:
    prefix = secrets.token_hex(4)
    raw_key = f'change_me_{prefix}_{secrets.token_urlsafe(32)}'
    return prefix, raw_key


def hash_api_key(raw_key: str) -> str:
    return hashlib.sha256(raw_key.encode()).hexdigest()

async def validate_api_key(db: SessionDep, raw_key: str = Depends(api_key_header)):
    now = datetime.now(timezone.utc)

    api_key = await db.scalar(
        select(ApiKey).where(
            ApiKey.key_hash == hash_api_key(raw_key),
            ApiKey.revoked_at.is_(None),
            or_(ApiKey.expires_at.is_(None), ApiKey.expires_at > now),
        )
    )

    if api_key is None:
        raise HTTPException(status_code=HTTPStatus.NOT_FOUND, detail='api_key not found')

    api_key.last_used_at = now
    await db.commit()
    return api_key


def require_scope(required_scope: Scope):
    async def check_scope(api_key: ApiKey = Depends(validate_api_key)):
        if required_scope not in api_key.scopes and Scope.ADMIN not in api_key.scopes:
            raise HTTPException(status_code=HTTPStatus.UNAUTHORIZED, detail='Not enough permission')
        return api_key

    return check_scope

async def revoke_api_key(session: AsyncSession, api_key_id: UUID, user_id: UUID) -> None:
    api_key = await session.scalar(
        select(ApiKey).where(
            ApiKey.id == api_key_id,
            ApiKey.user_id == user_id,
            ApiKey.revoked_at.is_(None)
        )
    )

    if api_key is None:
        raise HTTPException(status_code=HTTPStatus.NOT_FOUND, detail='api_key not found')

    api_key.revoked_at = datetime.now(timezone.utc)
    await session.commit()


async def list_api_key(session: AsyncSession, user_id: UUID):
    api_keys = await session.scalars(
        select(ApiKey).where(ApiKey.user_id == user_id, ApiKey.revoked_at.is_(None))
    )
    return api_keys.all()
