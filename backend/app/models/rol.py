from app.extensions import db
from app.models.base_model import BaseModel

class Rol(BaseModel):
    __tablename__ = "roles"

    nombre = db.Column(db.String(20), unique=True, nullable=False)

    def to_dict(self):
        return {"id": self.id, "nombre": self.nombre}