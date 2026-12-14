# 🕷️ PoliformaT Scraper (Clases 3 + 4)

Programa en Python que abre Chrome, espera a que inicies sesión en **PoliformaT**
(con tu 2FA), lee tus **tareas y exámenes pendientes**, los guarda en
`data/pendientes.json` y los muestra en una tabla en la terminal.

```text
poliformat-scraper/
├── main.py                 ← Orquestador: ejecuta todo en orden
└── src/
    ├── config.py           ← ✏️ EL ÚNICO ARCHIVO QUE TIENES QUE EDITAR
    ├── backend/
    │   ├── auth.py         ← Abre Chrome y espera tu login + 2FA
    │   └── scraper.py      ← Navega a la página y copia el HTML
    ├── frontend/
    │   └── cli.py          ← Tabla bonita en la terminal (rich)
    └── helpers/
        ├── parser.py       ← Saca título / asignatura / fecha (BeautifulSoup)
        └── storage.py      ← Guarda el JSON en data/
```

---

## 1. Requisitos

- **Python 3.10 o superior** → compruébalo con `python --version`
- **Google Chrome** instalado (el driver lo descarga Selenium solo)
- Recomendado: **uv** → <https://docs.astral.sh/uv/getting-started/installation/>

---

## 2. Instalación

### Opción A — Con `uv` (recomendada, la que usamos en clase)

```bash
cd poliformat-scraper
uv sync            # crea .venv e instala selenium, beautifulsoup4 y rich
uv run main.py     # ejecuta el programa dentro del entorno
```

`uv run` usa automáticamente el entorno `.venv`: no hace falta activarlo.

### Opción B — Entorno virtual tradicional (`venv` + `pip`)

```bash
cd poliformat-scraper
python -m venv .venv
```

Activa el entorno:

| Sistema               | Comando                        |
|-----------------------|--------------------------------|
| Windows (PowerShell)  | `.venv\Scripts\Activate.ps1`   |
| Windows (CMD)         | `.venv\Scripts\activate.bat`   |
| macOS / Linux         | `source .venv/bin/activate`    |

Verás `(.venv)` al principio de la línea. Después:

```bash
pip install selenium beautifulsoup4 rich
python main.py
```

> 💡 Si PowerShell dice que "la ejecución de scripts está deshabilitada", ejecuta
> una vez: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

---

## 3. Rellenar `src/config.py` con F12 🔍

Al principio `config.py` tiene textos `PON_AQUI_...`. Si ejecutas así, verás un
aviso amarillo: es normal. Vamos a encontrar las clases reales.

### Paso a paso

1. Abre **PoliformaT** en Chrome e inicia sesión.
2. Ve a la página donde ves tus **pendientes** (tareas, exámenes...).
   Si no es `https://poliformat.upv.es/portal`, copia esa URL en `URL_OBJETIVO`.
3. Pulsa **`F12`** → se abren las *DevTools* (herramientas de desarrollador).
4. Pulsa **`Ctrl + Shift + C`** (Mac: `Cmd + Shift + C`) → se activa el selector 🔲↖.
5. Pasa el ratón por encima de **una tarea**: se ilumina en azul.
   Haz **clic**. En la pestaña **Elements** se marca una línea del HTML.

```text
 ┌──────────────── Página ───────────────┐   ┌──────────── Elements ─────────────┐
 │                                       │   │ <ul class="lista">                │
 │  ┌─────────────────────────────────┐  │   │ ▼ <li class="fila-tarea">  ◀── CONTENEDOR
 │  │ Práctica 3 · Redes · 20/12      │◀─┼───│     <span class="titulo">…  ◀── TÍTULO
 │  └─────────────────────────────────┘  │   │     <span class="asig">…    ◀── ASIGNATURA
 │  ┌─────────────────────────────────┐  │   │     <span class="fecha">…   ◀── FECHA
 │  │ Examen parcial · Mates · 08/01  │  │   │   </li>                           │
 │  └─────────────────────────────────┘  │   │ ▶ <li class="fila-tarea">…</li>   │
 └───────────────────────────────────────┘   └───────────────────────────────────┘
          (los nombres de clase son un EJEMPLO: los tuyos serán distintos)
```

6. Sube por el árbol hasta la caja que envuelve **la tarea entera** (la fila).
   Su `class` va en **`CLASE_CONTENEDOR_ITEM`**.
7. Despliega esa fila (▶) y busca dentro las cajas del **título**, la
   **asignatura** y la **fecha**. Sus `class` van en `CLASE_TITULO`,
   `CLASE_ASIGNATURA` y `CLASE_FECHA`.

```python
# src/config.py (ejemplo inventado)
CLASE_CONTENEDOR_ITEM: str = "fila-tarea"
CLASE_TITULO: str = "titulo"
CLASE_ASIGNATURA: str = "asig"
CLASE_FECHA: str = "fecha"
```

### ⚠️ Errores típicos

| Problema | Solución |
|----------|----------|
| Pusiste `".fila-tarea"` | Quita el punto: `"fila-tarea"` |
| La clase tiene espacios: `"fila-tarea destacada"` | Elige **una sola** palabra |
| La tabla sale vacía | Comprueba la clase: en *Elements* pulsa `Ctrl + F`, escribe `.tu-clase` y mira cuántas coincidencias salen |
| Todo sale "Sin título" / "Sin fecha" | Esas clases no están **dentro** del contenedor; revisa el árbol |
| Las clases tienen nombres raros (`css-1x9ab`) | Cambian a menudo: busca otra clase más estable de la misma caja |

---

## 4. Ejecutar 🚀

```bash
uv run main.py
```

1. Se abre Chrome en la página de login.
2. Inicia sesión y **acepta el 2FA en tu móvil**.
3. Cuando veas tus asignaturas, vuelve a la terminal y pulsa **ENTER**.
4. Verás la tabla y el archivo `data/pendientes.json`:

```json
{
    "ultima_actualizacion": "2026-12-14T10:30:00",
    "total_pendientes": 2,
    "items": [
        { "titulo": "Práctica 3", "asignatura": "Redes", "fecha": "20/12/2026" },
        { "titulo": "Examen parcial", "asignatura": "Matemáticas", "fecha": "08/01/2027" }
    ]
}
```

> 🔒 Tu sesión queda guardada en la carpeta `chrome_profile/`, así que la próxima
> vez seguramente no tendrás que repetir el 2FA. **Contiene tus cookies:**
> está en `.gitignore`, no la compartas ni la subas a GitHub.
>
> Si Chrome da error al arrancar, cierra otras ventanas de Chrome que usen ese
> mismo perfil o borra la carpeta `chrome_profile/` y vuelve a intentarlo.
