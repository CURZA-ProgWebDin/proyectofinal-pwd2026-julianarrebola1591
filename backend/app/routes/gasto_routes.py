from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from app.controllers import gasto_controller
from app.utils.decorators import admin_required

gastos_bp = Blueprint("gastos_bp", __name__, url_prefix="/api/gastos")


@gastos_bp.get("")
@jwt_required()
def listar():
    usuario_id = int(get_jwt_identity())
    return jsonify(gasto_controller.listar(usuario_id)), 200


@gastos_bp.get("/<int:gasto_id>")
@jwt_required()
def buscar(gasto_id):
    usuario_id = int(get_jwt_identity())
    return jsonify(gasto_controller.buscar(gasto_id, usuario_id)), 200


@gastos_bp.post("")
@jwt_required()
def crear():
    usuario_id = int(get_jwt_identity())
    data = request.get_json(silent=True) or {}
    gasto = gasto_controller.crear(
        usuario_id,
        data.get("categoria_id"),
        data.get("monto"),
        data.get("descripcion"),
        data.get("fecha"),
    )
    return jsonify(gasto), 201


## Falta armar Actualizar y eliminar

@gastos_bp.put("/<int:gasto_id>")
@admin_required
def actualizar(gasto_id):
    data = request.get_json(silent=True) or {}
    gasto = gasto_controller.actualizar(
        gasto_id, data.get("nombre"), data.get("descripcion")
    )
    return jsonify(gasto), 200


@gastos_bp.delete("/<int:gasto_id>")
@admin_required
def eliminar(gasto_id):
    gasto_controller.eliminar(gasto_id)
    return jsonify({"mensaje": "Categoría eliminada"}), 200