"""
PARTE 2 — Gemini lee tu PDF y te prepara el examen
===================================================

Sube un PDF a Gemini y le pide un resumen, trampas típicas y preguntas
tipo test. El resultado se muestra en la terminal y se guarda en
resultado_estudio.md.

Ejecuta:  uv run parte2_gemini_pdf.py
"""

import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel

# ╔══════════════════════════════════════════════════════════════════╗
# ║               🧪 ZONA DE EXPERIMENTACIÓN (¡TOCA AQUÍ!)          ║
# ╚══════════════════════════════════════════════════════════════════╝

# El PDF que quieres estudiar (ponlo en esta misma carpeta).
RUTA_DOCUMENTO = "apuntes.pdf"

# Creatividad del modelo: 0.0 = preciso y repetible · 1.0+ = creativo y variado.
TEMPERATURA = 0.2

# Las "instrucciones de sistema": el papel y las reglas que seguirá la IA.
SYSTEM_PROMPT = """
Eres un profesor universitario experto y paciente que ayuda a estudiantes
a preparar exámenes. Trabajas EXCLUSIVAMENTE con el documento adjunto:
no inventes información que no aparezca en él.

Responde en español y en formato Markdown con estas tres secciones:

## 🧠 5 conceptos clave
Lista numerada con los 5 conceptos más importantes del documento.
Cada uno con una explicación clara de 2-3 frases.

## ⚠️ Trampas comunes
Errores típicos o confusiones frecuentes que cometen los estudiantes con
este temario, y cómo evitarlos.

## 📝 3 preguntas tipo test
Tres preguntas de opción múltiple (A, B, C, D) basadas en el documento.
Después de cada pregunta indica la respuesta correcta y una breve
justificación citando la parte del documento en la que se basa.
""".strip()

# ════════════════════════════════════════════════════════════════════

MODELO = "gemini-3.5-flash-lite"
RUTA_SALIDA = "resultado_estudio.md"

console = Console()


def salir_con_error(titulo: str, mensaje: str) -> None:
    console.print(Panel(mensaje, title=f"❌ {titulo}", border_style="red"))
    sys.exit(1)


def main() -> None:
    console.print(Panel.fit("✨ [bold]Parte 2: Gemini + PDF[/bold]"))

    # 1) Comprobar la clave de API
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key or api_key.startswith("PEGA_AQUI"):
        salir_con_error(
            "Falta la clave de API",
            "No encuentro una GEMINI_API_KEY válida.\n\n"
            "1. Consigue tu clave gratis en https://aistudio.google.com (botón 'Get API key').\n"
            "2. Copia el archivo [bold].env.example[/bold] y renómbralo a [bold].env[/bold].\n"
            '3. Dentro, pon: GEMINI_API_KEY="AIzaSy...tu_clave..."',
        )

    # 2) Comprobar el documento
    if not os.path.isfile(RUTA_DOCUMENTO):
        salir_con_error(
            "Falta el documento",
            f"No encuentro el archivo [bold]{RUTA_DOCUMENTO}[/bold] en {os.getcwd()}\n\n"
            "Copia aquí un PDF con tus apuntes y llámalo así, o cambia "
            "RUTA_DOCUMENTO en la zona de experimentación.",
        )

    client = genai.Client(api_key=api_key)

    try:
        # 3) Subir el archivo a Gemini
        with console.status(f"📤 Subiendo [bold]{RUTA_DOCUMENTO}[/bold]..."):
            archivo = client.files.upload(file=RUTA_DOCUMENTO)

        # 4) Pedir el análisis
        with console.status(
            f"🧠 {MODELO} está leyendo el documento (temperatura={TEMPERATURA})..."
        ):
            respuesta = client.models.generate_content(
                model=MODELO,
                contents=[archivo, "Analiza el documento adjunto siguiendo tus instrucciones."],
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    temperature=TEMPERATURA,
                ),
            )
    except errors.APIError as error:
        salir_con_error(
            "Error de la API de Gemini",
            f"{error}\n\nRevisa que tu clave sea correcta y que no hayas superado "
            "el límite gratuito (espera un minuto y vuelve a probar).",
        )
        return

    texto = respuesta.text or "_(Gemini no devolvió texto. Prueba con otro PDF o prompt.)_"

    # 5) Mostrar y guardar
    console.print()
    console.print(Markdown(texto))

    with open(RUTA_SALIDA, "w", encoding="utf-8") as salida:
        salida.write(texto)

    console.print(f"\n[green]💾 Resultado guardado en[/green] [bold]{RUTA_SALIDA}[/bold]")


if __name__ == "__main__":
    main()
