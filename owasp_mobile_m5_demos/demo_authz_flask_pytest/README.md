# Demo – Autenticación/Autorización deficientes (M5 2014)
## Idea
Demostrar (con evidencia) que:
- **Un token válido NO debe dar permisos de administrador**
- El backend debe validar autorización **en servidor** en cada acción crítica.

Usamos una API local de laboratorio + pruebas automatizadas (**pytest**) que:
- FALLAN con la versión vulnerable (usuario básico logra acción admin)
- PASAN con la versión corregida (usuario básico recibe 403)

## Qué vas a capturar
**ANTES (vulnerable):**
- `pytest` mostrando fallo (esperaba 403, recibió 200)
- Fragmento del endpoint donde falta validar `role == "admin"`

**DESPUÉS (corregido):**
- `pytest` pasando con `403 Forbidden` para usuario básico
- Fragmento del fix (check de rol)

## Pasos
1) Instala dependencias (solo una vez):
- `python -m venv .venv`
- `.\.venv\Scripts\activate`
- `pip install -r requirements.txt`

2) Corre las pruebas en modo VULNERABLE:
- **CMD:** `set APP_VARIANT=vulnerable && pytest -q`
- **PowerShell:** `$env:APP_VARIANT="vulnerable"; pytest -q`

📌 Captura sugerida: pantalla de pytest fallando.

3) Corre las pruebas en modo FIXED:
- **CMD:** `set APP_VARIANT=fixed && pytest -q`
- **PowerShell:** `$env:APP_VARIANT="fixed"; pytest -q`

📌 Captura sugerida: pantalla de pytest pasando.

## Nota para tu sustentación (1 frase)
“Ocultar un botón en la app no es autorización: el servidor debe decidir permisos y bloquear acciones críticas con 403 si el rol no corresponde.”
