from flask import Flask
from flask_cors import CORS

from .extensions import db, jwt, migrate
from .config import Config


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    jwt.init_app(app)
    migrate.init_app(app, db)
    CORS(app)

    from app import models

    from app.routes.auth_routes import auth_bp
    from app.routes.categoria_routes import categorias_bp
    from app.routes.gasto_routes import gastos_bp
    from app.routes.ingreso_routes import ingresos_bp
    from app.routes.presupuesto_routes import presupuestos_bp
    from app.routes.estadistica_routes import estadisticas_bp
    from app.routes.reporte_routes import reportes_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(categorias_bp)
    app.register_blueprint(gastos_bp)
    app.register_blueprint(ingresos_bp)
    app.register_blueprint(presupuestos_bp)
    app.register_blueprint(estadisticas_bp)
    app.register_blueprint(reportes_bp)

    return app