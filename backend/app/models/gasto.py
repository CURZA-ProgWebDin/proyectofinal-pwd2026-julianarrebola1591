from app.models.base_model import BaseModel
from app.extensions import db

class Gasto(BaseModel):
    __tablename__ = "gastos"

    usuario_id = db.Column(db.Integer, db.ForeignKey("usuarios.id", ondelete="CASCADE"), nullable=False)
    categoria_id = db.Column(db.Integer, db.ForeignKey("categorias.id"), nullable=False)
    monto = db.Column(db.Numeric(10, 2), nullable=False)
    descripcion = db.Column(db.String(255))
    fecha = db.Column(db.Date, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "usuario_id": self.usuario_id,
            "categoria_id": self.categoria_id,
            "categoria_nombre": self.categoria.nombre if self.categoria else None,
            "monto": float(self.monto),
            "descripcion": self.descripcion,
            "fecha": self.fecha.isoformat(),
        }