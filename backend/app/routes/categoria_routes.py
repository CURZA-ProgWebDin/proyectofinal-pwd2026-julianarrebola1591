from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required

from app.controllers import categoria_controller
from app.utils.decorators import admin_required

categorias_bp = Blueprint("categorias_bp", __name__, url_prefix="/api/categorias")


@categorias_bp.get("")
@jwt_required()
def listar():
    return jsonify(categoria_controller.listar()), 200


@categorias_bp.get("/<int:categoria_id>")
@jwt_required()
def buscar(categoria_id):
    return jsonify(categoria_controller.buscar(categoria_id)), 200


@categorias_bp.post("")
@admin_required
def crear():
    data = request.get_json(silent=True) or {}
    categoria = categoria_controller.crear(data.get("nombre"), data.get("descripcion"))
    return jsonify(categoria), 201


@categorias_bp.put("/<int:categoria_id>")
@admin_required
def actualizar(categoria_id):
    data = request.get_json(silent=True) or {}
    categoria = categoria_controller.actualizar(
        categoria_id, data.get("nombre"), data.get("descripcion")
    )
    return jsonify(categoria), 200


@categorias_bp.delete("/<int:categoria_id>")
@admin_required
def eliminar(categoria_id):
    categoria_controller.eliminar(categoria_id)
    return jsonify({"mensaje": "Categoría eliminada"}), 200