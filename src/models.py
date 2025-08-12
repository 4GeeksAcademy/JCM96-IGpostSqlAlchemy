from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, ForeingKey
from sqlalchemy.orm import Mapped, mapped_column

db = SQLAlchemy()

class User(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean(), nullable=False)

    posts = db.relationship('post', back_populates='user')

    def serialize(self):
        return {
            "id": self.id,
            "email": self.email,
            # do not serialize the password, its a security breach
        }

class publicacion(db.model):
    id: Mapped[int] = mapped_column(primary_key=true)

    # Fk que señala a id_usuario
    user_id: Mapped[int] = mapped_column(ForeingKey("user.id"))
    imagen_url: Mapped[str] = mapped_column(String(250), nullable=False)
    caption: Mapped[str] = mapped_column(String(250), nullable=True)
    