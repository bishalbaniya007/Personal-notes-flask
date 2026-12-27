from sqlalchemy import Integer, String, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.extensions import db, login_manager
from flask_login import UserMixin
from datetime import datetime, timezone

@login_manager.user_loader
def load_user(user_id):
  return db.session.get(User, int(user_id))

class User(UserMixin, db.Model):
  __tablename__ = "users"
  id:Mapped[int] = mapped_column(primary_key=True)
  username:Mapped[str] = mapped_column(String(20), nullable=False, unique=True)
  email:Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
  password_hash:Mapped[str] = mapped_column(String(256), nullable=False)

  notes:Mapped[list["Note"]] = relationship(back_populates="user", cascade="all, delete-orphan")

class Note(db.Model):
  __tablename__ = "notes"
  id:Mapped[int] = mapped_column(primary_key=True)
  title:Mapped[str] = mapped_column(String(50), nullable=False)
  content:Mapped[str] = mapped_column(Text, nullable=False)
  user_id:Mapped[int] = mapped_column(ForeignKey('users.id'), nullable=False)
  created_at:Mapped[datetime] = mapped_column(default=lambda: datetime.now(timezone.utc))

  user:Mapped["User"] = relationship(back_populates="notes")