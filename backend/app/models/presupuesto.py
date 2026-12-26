from app.models.base_model import BaseModel
from app.extensions import db

class Presupuesto(BaseModel):
    __tablename__ = "presupuestos"

    usuario_id = db.Column(db.Integer, db.ForeignKey("usuarios.id", ondelete="CASCADE"), nullable=False)
    categoria_id = db.Column(db.Integer, db.ForeignKey("categorias.id"), nullable=True)  # null = presupuesto general
    monto_limite = db.Column(db.Numeric(10, 2), nullable=False)
    mes = db.Column(db.Integer, nullable=False)
    anio = db.Column(db.Integer, nullable=False)

    __table_args__ = (
        db.UniqueConstraint("usuario_id", "categoria_id", "mes", "anio", name="uq_presupuesto_periodo"),
    )

    def to_dict(self):
        return {
            "id": self.id,
            "usuario_id": self.usuario_id,
            "categoria_id": self.categoria_id,
            "monto_limite": float(self.monto_limite),
            "mes": self.mes,
            "anio": self.anio,
        }