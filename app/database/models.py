from datetime import date

from sqlalchemy import (
    String,
    Integer,
    Date,
    ForeignKey,
    UniqueConstraint
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    username: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False
    )

    hashed_password: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    games = relationship("Game", back_populates="user")


class Game(Base):
    __tablename__ = "games"

    __table_args__ = (
        UniqueConstraint("user_id", "game_date"),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )

    game_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    secret_number: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    attempts_used: Mapped[int] = mapped_column(
        Integer,
        default=0
    )

    status: Mapped[str] = mapped_column(
        String(20),
        default="playing"
    )

    user = relationship("User", back_populates="games")