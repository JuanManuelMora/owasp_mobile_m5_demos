from flask import Flask, request, jsonify

app = Flask(__name__)

# Tokens de laboratorio (simplificados para la demo)
TOKENS = {
    "user-token": "user",
    "admin-token": "admin",
}

def role_from_token():
    token = request.headers.get("Authorization", "").replace("Bearer ", "").strip()
    return TOKENS.get(token)

@app.get("/user/balance")
def balance():
    role = role_from_token()
    if not role:
        return jsonify({"error": "unauthenticated"}), 401
    return jsonify({"balance": 1200, "role": role}), 200

# ❌ VULNERABLE: permite reembolso a cualquier usuario autenticado (no verifica rol admin)
@app.post("/admin/refund")
def refund():
    role = role_from_token()
    if not role:
        return jsonify({"error": "unauthenticated"}), 401

    # FALTA: validar role == "admin"
    return jsonify({"status": "refund approved", "by_role": role}), 200
