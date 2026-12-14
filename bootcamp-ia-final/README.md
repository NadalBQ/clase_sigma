# 🎓 Bootcamp IA — Proyecto final (Clases 5 + 6)

Tres scripts para ver tres formas de usar la IA:

| Script | Qué hace | ¿Internet? | ¿API key? |
|--------|----------|:---:|:---:|
| `parte1_ml_clasico.py` | Predice tu nota con un **Random Forest** (scikit-learn) | No | No |
| `parte2_gemini_pdf.py` | **Gemini** lee tu PDF y genera resumen + test | Sí | Sí (gratis) |
| `parte3_bonus_local_ollama.py` | Un LLM **en tu ordenador** (Ollama) organiza tus tareas | No | No |

---

## 1. Consigue tu API Key gratuita de Gemini 🔑

1. Entra en **<https://aistudio.google.com>** con una cuenta personal **`@gmail.com`**.
   (Las cuentas de la universidad a veces tienen AI Studio bloqueado.)
2. Acepta los términos la primera vez.
3. Pulsa **"Get API key"** → **"Create API key"**.
4. Copia la clave (empieza por `AIzaSy...`).
5. En la carpeta del proyecto, copia `.env.example` como `.env`:

   ```bash
   # Windows (PowerShell)
   Copy-Item .env.example .env
   # macOS / Linux
   cp .env.example .env
   ```

6. Abre `.env` y pega tu clave:

   ```env
   GEMINI_API_KEY="AIzaSy...tu_clave_real..."
   ```

> 🔒 `.env` está en `.gitignore`. **Nunca** subas tu clave a GitHub ni la pegues en el chat de clase.

---

## 2. Instalar y ejecutar 🚀

```bash
cd bootcamp-ia-final
uv sync
```

### Parte 1 — ML clásico

```bash
uv run parte1_ml_clasico.py
```

Te pide 4 datos (horas de estudio, asistencia, prácticas, nota anterior) y predice tu nota final.

### Parte 2 — Gemini + PDF

Copia un PDF con apuntes en esta carpeta y llámalo `apuntes.pdf` (o cambia `RUTA_DOCUMENTO`).

```bash
uv run parte2_gemini_pdf.py
```

El resultado aparece en la terminal y se guarda en `resultado_estudio.md`.

### Parte 3 — Bonus: IA local con Ollama

```bash
uv run parte3_bonus_local_ollama.py
```

Necesita [Ollama](https://ollama.com/download) instalado y `ollama pull llama3.2`.
Si no lo tienes, el script te explica cómo instalarlo en casa.

---

## 3. Retos rápidos en clase 🧪

Todos se hacen editando la **zona de experimentación** de `parte2_gemini_pdf.py`.

### Reto 1 — El profesor pirata 🏴‍☠️
Añade al `SYSTEM_PROMPT`: *"Explica todo como si fueras un pirata del siglo XVII"*.
Ejecuta con `TEMPERATURA = 0.2` y luego con `TEMPERATURA = 1.2`.
👉 ¿Cambia el contenido o solo el estilo? ¿Cuál es más fiable para estudiar?

### Reto 2 — Flashcards para Anki 🃏
Cambia el `SYSTEM_PROMPT` para que genere **10 flashcards** en una tabla Markdown
con columnas `Pregunta | Respuesta`, y nada más.
👉 ¿Respeta el formato? Prueba a bajar la temperatura a `0.0` si se "despista".

### Reto 3 — Misma pregunta, tres temperaturas 🌡️
Ejecuta el script 3 veces con `TEMPERATURA = 0.0`, `0.7` y `1.5`.
Renombra cada `resultado_estudio.md` antes de la siguiente ejecución y compáralos.
👉 ¿Con cuál se repiten exactamente las preguntas tipo test? ¿Con cuál aparecen errores o datos inventados?
