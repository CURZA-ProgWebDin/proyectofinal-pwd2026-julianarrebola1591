from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from app.controllers import auth_controller

auth_bp = Blueprint("auth_bp", __name__, url_prefix="/api/auth")

@auth_bp.post("/register")
def register():
    data = request.get_json(silent=True) or {}
    usuario = auth_controller.registrar(
        data.get("nombre"), data.get("email"), data.get("password")
    )
    return jsonify(usuario), 201

@auth_bp.post("/login")
def login():
    data = request.get_json(silent=True) or {}
    return jsonify(auth_controller.login(data.get("nombre"), data.get("password"))), 200


@auth_bp.post("/refresh")
@jwt_required(refresh=True)
def refresh():
    return jsonify(auth_controller.refrescar(get_jwt_identity())), 200


@auth_bp.get("/me")
@jwt_required()
def me():
    return jsonify(auth_controller.obtener_perfil(get_jwt_identity())), 200