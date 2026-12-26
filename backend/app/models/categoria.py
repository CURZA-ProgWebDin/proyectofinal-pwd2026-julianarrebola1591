from app.models.base_model import BaseModel
from app.extensions import db

class Categoria(BaseModel):
    __tablename__ = "categorias"

    nombre = db.Column(db.String(80), unique=True, nullable=False)
    descripcion = db.Column(db.String(255))

    gastos = db.relationship("Gasto", backref="categoria", lazy=True)
    presupuestos = db.relationship("Presupuesto", backref="categoria", lazy=True)

    def to_dict(self):
        return {"id": self.id, "nombre": self.nombre, "descripcion": self.descripcion, "created_at": self.created_at, "updated_at": self.updated_at}