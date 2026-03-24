from flask import Flask, jsonify, request
from datetime import datetime
import re

app = Flask(__name__)


# Lista de contraseñas comunes para evaluar la seguridad de la contraseña ingresada
COMMON_PASSWORDS = [
    "123456",
    "123456789",
    "password",
    "qwerty",
    "admin",
    "abc123",
    "123123",
    "welcome",
    "1234",
    "password123"
]

# Función para evaluar la seguridad de una contraseña
def evaluate_password(password):
    length = len(password)
    has_uppercase = any(char.isupper() for char in password)
    has_lowercase = any(char.islower() for char in password)
    has_numbers = any(char.isdigit() for char in password)
    has_special_characters = bool(re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=/\\\[\];']", password))
    is_common = password.lower() in [p.lower() for p in COMMON_PASSWORDS]

    score = 0
# Asignamos puntos según las características de la contraseña
    if length >= 8:
        score += 1
    if length >= 12:
        score += 1
    if has_uppercase:
        score += 1
    if has_lowercase:
        score += 1
    if has_numbers:
        score += 1
    if has_special_characters:
        score += 1
    if is_common:
        score -= 2

    if score <= 2:
        strength = "weak"
    elif score <= 4:
        strength = "medium"
    else:
        strength = "strong"

    recommendations = []

    if length < 8:
        recommendations.append("Use al menos 8 caracteres")
    if not has_uppercase:
        recommendations.append("Agregue al menos una letra mayúscula")
    if not has_lowercase:
        recommendations.append("Agregue al menos una letra minúscula")
    if not has_numbers:
        recommendations.append("Agregue al menos un número")
    if not has_special_characters:
        recommendations.append("Agregue al menos un carácter especial")
    if is_common:
        recommendations.append("No use contraseñas comunes o fáciles de adivinar")

    if not recommendations:
        recommendations.append("La contraseña cumple buenas prácticas básicas")

    return {
        "length": length,
        "has_uppercase": has_uppercase,
        "has_lowercase": has_lowercase,
        "has_numbers": has_numbers,
        "has_special_characters": has_special_characters,
        "is_common_password": is_common,
        "strength": strength,
        "recommendations": recommendations
    }

# Rutas del API
# Endpoint de bienvenida
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Bienvenido a la API para contrasenas seguras",
        "version": "1.0.0",
        "author": "Grupo 9 - Juan Diego Guevara, Luis Quishpe, Miguel Perez",
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }), 200

# Endpoint para verificar el estado del API
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "service": "contraseña_segura",
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }), 200

# Endpoint para mostrar la documentación básica del API
@app.route("/docs", methods=["GET"])
def docs():
    return jsonify({
        "endpoints": {
            "GET /": "Mensaje de bienvenida",
            "GET /health": "Verifica si el API está activo",
            "GET /docs": "Documentación básica",
            "POST /check-password": "Analiza la seguridad de una contraseña"
        },
        "example_request": {
            "password": "MiClave123!"
        },
        "example_response": {
            "length": 11,
            "has_uppercase": True,
            "has_lowercase": True,
            "has_numbers": True,
            "has_special_characters": True,
            "is_common_password": False,
            "strength": "strong",
            "recommendations": [
                "La contraseña cumple buenas prácticas básicas"
            ]
        }
    }), 200

# Endpoint para analizar la seguridad de una contraseña
@app.route("/check-password", methods=["POST"])
def check_password():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Debe enviar un JSON válido"}), 400

    if "password" not in data:
        return jsonify({"error": "Falta el campo requerido: password"}), 400

    password = data["password"]

    if not isinstance(password, str):
        return jsonify({"error": "El campo 'password' debe ser de tipo texto"}), 400

    if password.strip() == "":
        return jsonify({"error": "La contraseña no puede estar vacía"}), 400

    result = evaluate_password(password)

    return jsonify({
        "password_analysis": result,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8081)