from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, ForeingKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

db = SQLAlchemy()

class Like(db.Model):
    __tablename__ = 'like'  # Nombre explícito de la tabla
    user_id: Mapped[int] = mapped_column(ForeingKey("user.id"))
    publicacion_id: Mapped[int] = mapped_column(ForeingKey("post.id"))

    
class User(db.Model):
    __tablename__ = 'user'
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
        }gi

class Post(db.Model):
    __tablename__ = 'post'
    id: Mapped[int] = mapped_column(primary_key=true)

    # Fk que señala a id_usuario
    user_id: Mapped[int] = mapped_column(ForeingKey("user.id"))
    imagen_url: Mapped[str] = mapped_column(String(250), nullable=False)
    caption: Mapped[str] = mapped_column(String(250), nullable=True)
    
