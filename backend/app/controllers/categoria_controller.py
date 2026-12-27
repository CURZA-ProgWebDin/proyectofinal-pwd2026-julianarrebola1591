from app.models.categoria import Categoria
from app.models.gasto import Gasto
from app.models.presupuesto import Presupuesto

from app.extensions import db

from app.utils.errors import AppError

NOMBRE_DEFAULT = "Otros"

def _es_default(categoria):
    return categoria.nombre.lower() == NOMBRE_DEFAULT.lower()


def _categoria_default():
    categoria = Categoria.query.filter(
        db.func.lower(Categoria.nombre) == NOMBRE_DEFAULT.lower()
    ).first()
    if not categoria:
        raise AppError("Categoria 'Otros' no existe, ejecutar el seeder")
    return categoria

def _existe_categoria(categoria_id):
    categoria = db.session.get(Categoria, categoria_id)
    if not categoria:
        raise AppError("Categoría no encontrada", 404)
    return categoria

def _validar_nombre(nombre, excluir_id=None):
    nombre = (nombre or "").strip()
    if not nombre:
        raise AppError("El nombre es obligatorio", 400)

    existente = Categoria.query.filter(
        db.func.lower(Categoria.nombre) == nombre.lower()
    ).first()
    if existente and existente.id != excluir_id:
        raise AppError("Ya existe una categoría con ese nombre", 409)
    return nombre

def _validar_descripcion(descripcion):
    descripcion = (descripcion or "").strip()
    if len(descripcion) > 255:
        raise AppError("La descripción es demaciado larga", 400)
    return descripcion or None

def listar():
    categorias = Categoria.query.order_by(Categoria.nombre).all()

    return [c.to_dict() for c in categorias]

def buscar(categoria_id):
    return _existe_categoria(categoria_id).to_dict()

def crear(nombre, descripcion):
    categoria = Categoria(
        nombre = _validar_nombre(nombre),
        descripcion = _validar_descripcion(descripcion),
    )
    db.session.add(categoria)
    db.session.commit()
    return categoria.to_dict()

def actualizar(categoria_id, nombre, descripcion):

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