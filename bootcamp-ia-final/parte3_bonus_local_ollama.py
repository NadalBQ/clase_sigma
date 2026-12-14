"""
PARTE 3 (BONUS) — IA local con Ollama, sin internet y sin API key
=================================================================

Este script usa SOLO la librería estándar de Python (urllib + json):
no necesita instalar nada con pip/uv. Envía tus tareas pendientes a un
modelo que corre en TU ordenador (llama3.2) y le pide un plan de estudio.

Ejecuta:  uv run parte3_bonus_local_ollama.py
     o:   python parte3_bonus_local_ollama.py
"""

import json
import urllib.error
import urllib.request

URL_OLLAMA = "http://localhost:11434/api/generate"
MODELO = "llama3.2"

# Tareas de ejemplo (¡puedes pegar aquí las de tu data/pendientes.json del scraper!)
TAREAS_PENDIENTES = [
    {"asignatura": "Matemáticas", "titulo": "Examen parcial de integrales", "fecha": "2026-12-18"},
    {"asignatura": "Programación", "titulo": "Entrega práctica 4: ficheros JSON", "fecha": "2026-12-16"},
    {"asignatura": "Física", "titulo": "Informe laboratorio de péndulo", "fecha": "2026-12-20"},
    {"asignatura": "Redes", "titulo": "Cuestionario tema 3 (TCP/IP)", "fecha": "2026-12-17"},
]


def construir_prompt(tareas: list[dict[str, str]]) -> str:
    lista = "\n".join(
        f"- [{t['fecha']}] {t['asignatura']}: {t['titulo']}" for t in tareas
    )
    return (
        "Eres un asistente que ayuda a estudiantes universitarios a organizarse.\n"
        "Estas son mis tareas pendientes:\n"
        f"{lista}\n\n"
        "Ordénalas por prioridad (la fecha más cercana primero) y proponme un plan "
        "de estudio breve día a día para esta semana. Responde en español, en "
        "menos de 200 palabras."
    )


def preguntar_a_ollama(prompt: str) -> str:
    cuerpo = json.dumps({"model": MODELO, "prompt": prompt, "stream": False}).encode("utf-8")
    peticion = urllib.request.Request(
        URL_OLLAMA,
        data=cuerpo,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(peticion, timeout=300) as respuesta:
        datos = json.loads(respuesta.read().decode("utf-8"))
    return datos.get("response", "").strip()


def explicar_instalacion() -> None:
    print(
        """
❌ No puedo conectar con Ollama en http://localhost:11434

Ollama permite ejecutar modelos de IA en tu propio ordenador. Para probarlo en casa:

  1. Descarga e instala Ollama desde  https://ollama.com/download
     (Windows, macOS y Linux).
  2. Abre una terminal y descarga el modelo (unos 2 GB):
         ollama pull llama3.2
  3. Asegúrate de que Ollama está en marcha (icono de la llama en la barra
     de tareas, o ejecuta:  ollama serve).
  4. Vuelve a ejecutar este script.

💡 Consejo: con 8 GB de RAM funciona; con 16 GB va mucho más fluido.
"""
    )


def main() -> None:
    print(f"🦙 Parte 3 (bonus): IA local con Ollama · modelo {MODELO}\n")
    prompt = construir_prompt(TAREAS_PENDIENTES)
    print("📨 Prompt enviado:\n")
    print(prompt)
    print("\n⏳ Pensando en local (la primera vez puede tardar un poco)...\n")

    try:
        texto = preguntar_a_ollama(prompt)
    except urllib.error.HTTPError as error:
        # Ollama responde, pero algo va mal (p. ej. el modelo no está descargado).
        print(f"❌ Ollama respondió con un error HTTP {error.code}.")
        print(f"   ¿Has descargado el modelo? Ejecuta:  ollama pull {MODELO}")
        return
    except urllib.error.URLError:
        explicar_instalacion()
        return
    except TimeoutError:
        print("⌛ Ollama ha tardado demasiado. Prueba con un modelo más pequeño o vuelve a intentarlo.")
        return

    print("🤖 Respuesta de la IA local:\n")
    print(texto or "(respuesta vacía)")


if __name__ == "__main__":
    main()
