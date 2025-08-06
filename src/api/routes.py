"""
This module takes care of starting the API Server, Loading the DB and Adding the endpoints
"""
from flask import Flask, request, jsonify, url_for, Blueprint
from api.models import db, User
from api.utils import generate_sitemap, APIException
from flask_cors import CORS
from flask_jwt_extended import create_access_token, get_jwt_identity, jwt_required, JWTManager
from flask_bcrypt import Bcrypt
from flask_jwt_extended import create_access_token, jwt_required

api = Blueprint('api', __name__)

# Allow CORS requests to this API
CORS(api)

#LOGIN
@api.route("/login", methods=["POST"])
def login():
    email = request.json.get("email", None)
    password = request.json.get("password", None)
    user = User.query.filter_by(email=email, password=password)
    if not user:
        return jsonify({"Error": "Creedenciales incorrectas"}), 401
    access_token = create_access_token(identity=email)
    return jsonify(access_token=access_token)

# Protejo la ruta con jwt_required, que expulsará solicitudes sin un JWT válido presente.
@api.route("/protected", methods=["GET"])
@jwt_required()             # hace que necesite un token si no trae un Bearer token rechaza la conexion.
def protected():
    # Access the identity of the current user with get_jwt_identity
    current_user = get_jwt_identity()
    print(current_user)
    return jsonify(logged_in_as=current_user), 200



if __name__ == "__main__":
    api.run()
