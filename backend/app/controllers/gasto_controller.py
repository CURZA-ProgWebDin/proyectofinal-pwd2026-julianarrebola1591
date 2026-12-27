from app.models.categoria import Categoria
from app.models.gasto import Gasto

from app.extensions import db

from app.utils.errors import AppError

from datetime import datetime

from decimal import Decimal, InvalidOperation

MONTO_MAXIMO = Decimal("99999999.99")
CENTAVOS = Decimal("0.01")


def _existe_gasto(gasto_id, usuario_id):
    gasto = Gasto.query.filter_by(id=gasto_id, usuario_id=usuario_id).first()
    if not gasto:
        raise AppError("Gasto no encontrado", 404)
    return gasto

def _validar_monto(monto):
    if monto is None or isinstance(monto, bool) or not isinstance(monto, (int, float, str)):
        raise AppError("El monto es obligatorio y debe ser un número", 400)

    try:
        valor = Decimal(str(monto).strip())
    except InvalidOperation:
        raise AppError("El monto debe ser un número. Usar el '.' como separador decimal", 400)

    if not valor:
        raise AppError("El monto es obligatorio", 400)

    if valor <= 0:
        raise AppError("El monto debe ser positivo", 400)

    if valor > MONTO_MAXIMO:
        raise AppError("El monto demasiado elevado", 400)

    if valor != valor.quantize(CENTAVOS):
        raise AppError("El monto admite como máximo 2 decimales", 400)

    return valor.quantize(CENTAVOS)

def _validar_descripcion(descripcion):
    descripcion = (descripcion or "").strip()
    if len(descripcion) > 255:
        raise AppError("La descripción es demaciado larga", 400)
    return descripcion or None

def _validar_fecha(fecha):
    if not isinstance(fecha, str) or not fecha.strip():
        raise AppError("La fecha es obligatoria", 400)

    try:
        return datetime.strptime(fecha.strip(), "%d-%m-%Y").date()
    except ValueError:
        raise AppError("Formato de fecha incorrecto, usá DD-MM-AAAA", 400)

def _validar_categoria(categoria_id):
    if not isinstance(categoria_id, int):
        raise AppError("La categoría es obligatoria", 400)

    categoria = db.session.get(Categoria, categoria_id)
    if not categoria:
        raise AppError("La categoría no existe", 404)
    return categoria.id

    
def listar(usuario_id):
    gastos = Gasto.query.filter_by(usuario_id=usuario_id).all()
    return [g.to_dict() for g in gastos]

def buscar(gasto_id, usuario_id):
    return _existe_gasto(gasto_id, usuario_id).to_dict()

def crear(usuario_id, categoria_id, monto, descripcion, fecha):
    gasto = Gasto(
        usuario_id = usuario_id,
        categoria_id = _validar_categoria(categoria_id),
        monto = _validar_monto(monto),
        descripcion = _validar_descripcion(descripcion),
        fecha = _validar_fecha(fecha),
    )
    db.session.add(gasto)
    db.session.commit()
    return gasto.to_dict()


#Actualizar y eliminar imcompletos

def actualizar(gasto_id, categoria_id, monto, descripcion, fecha):

    categoria = _existe_categoria(categoria_id)
    nombre = _validar_nombre(nombre, excluir_id=categoria.id)

    if _es_default(categoria) and nombre.lower() != NOMBRE_DEFAULT.lower():
        raise AppError(f"La categoría '{NOMBRE_DEFAULT}' no se puede renombrar", 400)

    
    categoria.nombre = nombre
    categoria.descripcion = _validar_descripcion(descripcion)
    db.session.commit()
    return categoria.to_dict()


def eliminar(categoria_id):
    categoria = _existe_categoria(categoria_id)

    if _es_default(categoria):
        raise AppError(f"La categoría '{NOMBRE_DEFAULT}' no se puede eliminar", 400)

    default = _categoria_default()

    gastos_default = Gasto.query.filter_by(categoria_id=categoria.id).update(
        {"categoria_id": default.id}
    )
    presupuestos_eliminados = Presupuesto.query.filter_by(
        categoria_id=categoria.id
    ).delete()

    db.session.delete(categoria)
    db.session.commit()

    return {
        "mensaje": "Categoría eliminada",
        "gastos_reasignados": gastos_default,
        "presupuestos_eliminados": presupuestos_eliminados,
    }