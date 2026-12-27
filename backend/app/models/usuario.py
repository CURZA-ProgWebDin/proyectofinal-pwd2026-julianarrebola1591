from datetime import datetime
from app.models.base_model import BaseModel
from app.extensions import db

class Usuario(BaseModel):
    __tablename__ = "usuarios"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100),unique=True,  nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    rol_id = db.Column(db.Integer, db.ForeignKey("roles.id"), nullable=False)

    rol = db.relationship("Rol")

    gastos = db.relationship("Gasto", backref="usuario", lazy=True, cascade="all, delete-orphan")
    ingresos = db.relationship("Ingreso", backref="usuario", lazy=True, cascade="all, delete-orphan")
    presupuestos = db.relationship("Presupuesto", backref="usuario", lazy=True, cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "email": self.email,
            "rol": self.rol.nombre,
        }