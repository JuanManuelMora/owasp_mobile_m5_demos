from cryptography.fernet import Fernet

# Laboratorio: cifrado simétrico con Fernet (incluye autenticación)
token = b"TOKEN_DEMO_USUARIO_ABC123"

# ✅ Generamos una llave (en una app real NO se guardaría así; aquí es solo demo)
key = Fernet.generate_key()
f = Fernet(key)

cipher = f.encrypt(token)

with open("session_token.enc", "wb") as out:
    out.write(cipher)

print("=== DEMO SEGURO (Cifrado real) ===")
print("Llave (solo demo):", key.decode("utf-8"))
print("Ciphertext guardado en session_token.enc (ilegible):", cipher)

# Demostración controlada: con la llave se puede descifrar
plain = f.decrypt(cipher)
print("Descifrado (con la llave):", plain.decode("utf-8"))

print("\nCaptura sugerida: muestra que session_token.enc es ilegible y que el descifrado requiere la llave.")
