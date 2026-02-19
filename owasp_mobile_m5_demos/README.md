# OWASP Mobile M5 – Demos locales (sin Android Studio)

Este paquete contiene 2 laboratorios **locales** para demostrar, con capturas de pantalla, cómo se materializan y cómo se corrigen:

1) **Criptografía insuficiente (M5 2016)** – ejemplo: “proteger” un token con Base64 (reversible) vs cifrado real.
2) **Autenticación/Autorización deficientes (M5 2014)** – ejemplo: backend que no valida permisos (usuario básico ejecuta acción admin) y corrección con autorización server-side.

> ⚠️ Uso educativo: todo está diseñado para ejecutarse **solo en tu computador**, contra código de laboratorio incluido aquí.

## Requisitos (Windows)
- **Python 3.10+** instalado (con `pip`).
- Recomendado: poder crear entornos virtuales (`python -m venv`).

## Instalación (una vez por demo)
En cada carpeta de demo:
1. Crear entorno virtual:
   - `python -m venv .venv`
2. Activar:
   - `.\.venv\Scripts\activate`
3. Instalar dependencias:
   - `pip install -r requirements.txt`

Luego sigue el README de cada demo para ejecutar.

## Sugerencia de capturas para tu presentación
- 1 captura de “Antes” (evidencia del fallo).
- 1 captura de “Después” (evidencia de la corrección).
- 1 mini captura del fragmento de código donde está el problema y el fix.
