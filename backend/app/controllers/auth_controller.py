from flask_jwt_extended import create_access_token, create_refresh_token
from werkzeug.security import generate_password_hash, check_password_hash

from app.extensions import db
from app.models.usuario import Usuario
from app.models.rol import Rol
from app.utils.errors import AppError

def _generar_token(usuario):
    return create_access_token(
        identity=str(usuario.id),
        additional_claims={"rol": usuario.rol.nombre},
    )

def registrar(nombre, email, password):
    nombre = (nombre or "").strip()
    email = (email or "").strip().lower()
    password = password or ""

    if not nombre or not email or not password:
        raise AppError("El nombre, email y contrseña son obligatorios", 400)
    if "@" not in email or "." not in email.split("@")[-1]:
        raise AppError("El email no es válido")
    if Usuario.query.filter_by(email=email).first():
        raise AppError("El email ya está registrado", 409)

    rol = Rol.query.filter_by(nombre="usuario").first()
    if not rol:
        raise AppError("Falta el rol 'usuario': correr el seeder", 500)

    usuario = Usuario(
        nombre=nombre,
        email=email,
        password_hash=generate_password_hash(password),
        rol_id=rol.id,
    )
    db.session.add(usuario)
    db.session.commit()
    return usuario.to_dict()

def login(nombre, password):
    nombre = (nombre or "").strip()
    usuario = Usuario.query.filter_by(nombre=nombre).first()

    if not usuario:
        raise AppError("El usuario no existe", 401)

    if not check_password_hash(usuario.password_hash, password or ""):
        raise AppError("Contraseña inválida", 401)

    return {
        "access_token": _generar_token(usuario),
        "refresh_token": create_refresh_token(identity=str(usuario.id)),
        "usuario": usuario.to_dict(),
    }

def refrescar(usuario_id):
    usuario = db.session.get(Usuario, int(usuario_id))
    if not usuario:
        raise AppError("Usuario no encontrado", 401)
    return {"access_token": _generar_token(usuario)}

def obtener_perfil(usuario_id):
    usuario = db.session.get(Usuario, int(usuario_id))
    if not usuario:
        raise AppError("Usuario no encontrado", 404)
    return usuario.to_dict()

