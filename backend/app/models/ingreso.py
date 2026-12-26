from app.models.base_model import BaseModel
from app.extensions import db

class Ingreso(BaseModel):
    __tablename__ = "ingresos"

    usuario_id = db.Column(db.Integer, db.ForeignKey("usuarios.id", ondelete="CASCADE"), nullable=False)
    monto = db.Column(db.Numeric(10, 2), nullable=False)
    fuente = db.Column(db.String(100))
    fecha = db.Column(db.Date, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "usuario_id": self.usuario_id,
            "monto": float(self.monto),
            "fuente": self.fuente,
            "fecha": self.fecha.isoformat(),
        }