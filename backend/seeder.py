import os
from werkzeug.security import generate_password_hash

from app import create_app
from app.extensions import db
from app.models.rol import Rol
from app.models.usuario import Usuario
from app.models.categoria import Categoria

ROLES = ["usuario", "admin"]

CATEGORIAS = [
    ("Mercaderia", "Supermercado y comidas"),
    ("Transporte", "Combustible, colectivo, taxi"),
    ("Servicios", "Luz, gas, agua, internet"),
    ("Vivienda", "Alquiler y expensas"),
    ("Salud", "Farmacia y consultas"),
    ("Educación", "Cursos, libros, materiales"),
    ("Entretenimiento", "Salidas, streaming, hobbies"),
    ("Otros", "Gastos sin categoría específica"),
]


def seed_roles():
    for nombre in ROLES:
        if not Rol.query.filter_by(nombre=nombre).first():
            db.session.add(Rol(nombre=nombre))
            print(f"Rol '{nombre}' creado.")
        else:
            print(f"Rol '{nombre}' ya existe, se omite.")
    db.session.commit()


def seed_admin():
    email = os.getenv("ADMIN_EMAIL", "admin@gastos.com")
    password = os.getenv("ADMIN_PASSWORD", "admin123")

    if Usuario.query.filter_by(email=email).first():
        print(f"Admin '{email}' ya existe, se omite.")
        return

    rol_admin = Rol.query.filter_by(nombre="admin").first()
    admin = Usuario(
        nombre="Administrador",
        email=email,
        password_hash=generate_password_hash(password),
        rol_id=rol_admin.id,
    )
    db.session.add(admin)
    db.session.commit()
    print(f"Admin '{email}' creado.")


def seed_categorias():
    for nombre, descripcion in CATEGORIAS:
        if not Categoria.query.filter_by(nombre=nombre).first():
            db.session.add(Categoria(nombre=nombre, descripcion=descripcion))
            print(f"Categoría '{nombre}' creada.")
        else:
            print(f"Categoría '{nombre}' ya existe, se omite.")
    db.session.commit()


def run_seed():
    app = create_app()
    with app.app_context():
        seed_roles()       # primero: el admin necesita que exista el rol
        seed_admin()
        seed_categorias()
    print("Seed completado.")


if __name__ == "__main__":
    run_seed()