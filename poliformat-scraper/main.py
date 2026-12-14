"""
Punto de entrada del scraper de PoliformaT.

Flujo:
  1. Abrir Chrome y esperar a que inicies sesión (backend/auth.py)
  2. Ir a la página de pendientes y copiar su HTML (backend/scraper.py)
  3. Extraer título, asignatura y fecha (helpers/parser.py)
  4. Guardar todo en data/pendientes.json (helpers/storage.py)
  5. Mostrar una tabla en la terminal (frontend/cli.py)

Ejecuta:  uv run main.py
"""

from selenium import webdriver

from src.backend.auth import iniciar_navegador_con_sesion
from src.backend.scraper import extraer_html_pendientes
from src.frontend.cli import mostrar_tabla_pendientes
from src.helpers.parser import parsear_elementos
from src.helpers.storage import guardar_en_json


def main() -> None:
    driver: webdriver.Chrome | None = None
    try:
        driver = iniciar_navegador_con_sesion()
        html = extraer_html_pendientes(driver)
        items = parsear_elementos(html)
        ruta_json = guardar_en_json(items)
        mostrar_tabla_pendientes(items, ruta_json)
    except KeyboardInterrupt:
        print("\n👋 Ejecución cancelada por el usuario.")
    finally:
        # Pase lo que pase, cerramos Chrome para no dejar procesos colgados.
        if driver is not None:
            driver.quit()


if __name__ == "__main__":
    main()
