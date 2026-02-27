from sqlalchemy import DateTime, ForeignKey, Integer, String, DateTime, Text, func
from datetime import datetime
from typing import Optional
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base_class import Base


class Linka(Base):
    """User model for database"""
    __tablename__ = "linka"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    short_code: Mapped[str] = mapped_column(Text, unique=True, index=True)
    original_url: Mapped[Optional[str]] = mapped_column(String(300), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), onupdate=func.now())
    clicks: Mapped[list["LinkaClick"]] = relationship("LinkaClick", back_populates="link", cascade="all, delete-orphan")


class LinkaClick(Base):
    """Record each click on a short link"""
    __tablename__ = "linka_clicks"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user_ip: Mapped[str] = mapped_column(String(45), nullable=False)  # IPv6 max length is 45
    linka_id: Mapped[int] = mapped_column(Integer, ForeignKey("linka.id", ondelete="CASCADE"), nullable=False)
    time_stamp: Mapped[datetime] = mapped_column(DateTime, server_default=func.now(), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    # Optional: backref to linka for easy access
    link: Mapped["Linka"] = relationship("Linka", back_populates="clicks")
