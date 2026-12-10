from enum import StrEnum
from sqlalchemy import Enum, true
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base


class UserRole(StrEnum):
    ADMIN = 'admin'
    USER = 'user'


class User(Base):
    __tablename__ = 'users'

    username: Mapped[str] = mapped_column(unique=True)
    email: Mapped[str] = mapped_column(unique=True)

    hashed_password: Mapped[str]

    role: Mapped[UserRole] = mapped_column(
        Enum(
            UserRole,
            values_callable=lambda role_enum: [
                role.value for role in role_enum
            ],
        ),
        default=UserRole.USER,
        server_default=UserRole.USER.value,
    )

    is_active: Mapped[bool] = mapped_column(
        default=True, server_default=true()
    )
