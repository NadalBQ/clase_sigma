"""
=====================================================================
  CONFIGURACIÓN DEL SCRAPER  ->  ¡ESTE ES EL ÚNICO ARCHIVO QUE TOCAS!
=====================================================================

Aquí le decimos al programa DÓNDE está la información dentro de la web.
Las páginas web están hechas de "cajas" (etiquetas HTML) y muchas de esas
cajas llevan un nombre llamado "class". Nosotros vamos a buscar esas
clases para encontrar cada tarea, su título, su asignatura y su fecha.

---------------------------------------------------------------------
  CÓMO ENCONTRAR LAS CLASES CON F12 (Chrome)
---------------------------------------------------------------------
1. Abre PoliformaT en Chrome e inicia sesión.
2. Ve a la página donde aparecen tus tareas / exámenes pendientes.
3. Pulsa F12 (o clic derecho > "Inspeccionar") para abrir las DevTools.
4. Pulsa Ctrl + Shift + C (en Mac: Cmd + Shift + C). Se activa el
   "selector de elementos": el ratón resalta cosas en la página.
5. Haz clic sobre UNA tarea de la lista. En la pestaña "Elements" se
   marcará una línea parecida a:

       <div class="fila-tarea"> ... </div>

6. Copia SOLO lo que hay entre comillas después de class=
   (en el ejemplo: fila-tarea) y pégalo en la constante que toque.

REGLAS IMPORTANTES:
  * Sin punto delante: escribe "fila-tarea", NO ".fila-tarea".
  * UNA sola clase: si ves class="fila-tarea destacada", elige solo
    una de las dos palabras (normalmente la más descriptiva).
    Selenium NO admite espacios en el nombre de clase.
  * El CONTENEDOR es la caja que envuelve una tarea entera (una fila).
    El TÍTULO, la ASIGNATURA y la FECHA son cajas que están DENTRO de
    esa fila. Truco: en "Elements", despliega la fila con la flechita
    para ver lo que tiene dentro.
  * Comprueba tu clase: en la pestaña "Elements" pulsa Ctrl + F y
    escribe .tu-clase (aquí SÍ con punto). Abajo verás "1 of N":
    N debería coincidir con el número de tareas que ves en pantalla.
"""

# ---------------------------------------------------------------------
# 1) Direcciones web (URLs)
# ---------------------------------------------------------------------

# Página donde inicias sesión (con usuario, contraseña y 2FA).
URL_LOGIN: str = "https://poliformat.upv.es"

# Página donde están los pendientes que queremos extraer.
# Si tus tareas aparecen en otra página, copia aquí la URL de la barra
# de direcciones de Chrome cuando estés viéndolas.
URL_OBJETIVO: str = "https://poliformat.upv.es/portal"

# ---------------------------------------------------------------------
# 2) Clases CSS (rellénalas usando F12 + Ctrl+Shift+C)
# ---------------------------------------------------------------------

# Clase de la caja que envuelve CADA tarea/examen (una fila completa).
CLASE_CONTENEDOR_ITEM: str = "PON_AQUI_LA_CLASE_DE_CADA_FILA"

# Clase del texto con el nombre de la tarea o del examen (dentro de la fila).
CLASE_TITULO: str = "PON_AQUI_LA_CLASE_DEL_TITULO"

# Clase del texto con el nombre de la asignatura (dentro de la fila).
CLASE_ASIGNATURA: str = "PON_AQUI_LA_CLASE_DE_LA_ASIGNATURA"

# Clase del texto con la fecha límite o fecha del examen (dentro de la fila).
CLASE_FECHA: str = "PON_AQUI_LA_CLASE_DE_LA_FECHA"
