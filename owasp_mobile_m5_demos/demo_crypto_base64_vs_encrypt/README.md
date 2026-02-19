# Demo – Criptografía insuficiente (M5 2016)
## Idea
Demostrar que **Base64 / encoding NO es cifrado**, porque es reversible; y contrastarlo con cifrado real.

## Qué vas a capturar
**ANTES (inseguro):**
- Archivo `session_token.txt` contiene un “secreto” *recuperable* (Base64).
- Consola mostrando que se recupera el token original.

**DESPUÉS (seguro):**
- Archivo `session_token.enc` queda ilegible.
- Consola mostrando que sin llave no se puede recuperar (y con llave sí, en laboratorio).

## Pasos
1) Instala dependencias (solo una vez):
- `python -m venv .venv`
- `.\.venv\Scripts\activate`
- `pip install -r requirements.txt`

2) Ejecuta el demo inseguro:
- `python demo_insecure_base64.py`

3) Abre `session_token.txt` y toma captura: verás un texto tipo `YWJjMTIz...`
   - (Ese “secreto” es recuperable)

4) Ejecuta el demo seguro:
- `python demo_secure_fernet.py`

5) Abre `session_token.enc` (binario/ilegible) y toma captura.
   - Toma captura también de la consola: muestra cifrado y (en laboratorio) descifrado con llave.

## Nota para tu sustentación (1 frase)
“Si el ‘secreto’ se puede revertir fácilmente, no es criptografía efectiva; el cifrado real depende de algoritmos correctos y de proteger la llave.”
