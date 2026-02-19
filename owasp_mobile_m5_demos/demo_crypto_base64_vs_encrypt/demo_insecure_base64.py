import base64

# Laboratorio: simulamos un 'token de sesión' guardado localmente
token = "TOKEN_DEMO_USUARIO_ABC123"

# ❌ Inseguro: Base64 es reversible (no es cifrado)
guardado = base64.b64encode(token.encode("utf-8")).decode("utf-8")

with open("session_token.txt", "w", encoding="utf-8") as f:
    f.write(guardado)

print("=== DEMO INSEGURO (Base64) ===")
print("Guardado en session_token.txt:", guardado)
print("Recuperado (prueba):", base64.b64decode(guardado).decode("utf-8"))
print("\nCaptura sugerida: abre session_token.txt y muestra que el valor es recuperable.")
