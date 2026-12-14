"""
Scraper: navega a la página de pendientes y devuelve su HTML completo.

Selenium se encarga de "mover" el navegador (como si fueras tú).
El análisis del HTML lo hace después BeautifulSoup (src/helpers/parser.py).
"""

from rich.console import Console
from selenium import webdriver
from selenium.common.exceptions import InvalidSelectorException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from src.config import CLASE_CONTENEDOR_ITEM, URL_OBJETIVO

SEGUNDOS_ESPERA: int = 10

console = Console()


def extraer_html_pendientes(driver: webdriver.Chrome) -> str:
    """Abre URL_OBJETIVO, espera a que cargue la lista y devuelve el HTML."""
    console.print(f"[cyan]🌐 Navegando a {URL_OBJETIVO} ...[/cyan]")
    driver.get(URL_OBJETIVO)

    try:
        # Esperamos (como máximo 10 s) a que aparezca al menos UNA fila.
        WebDriverWait(driver, SEGUNDOS_ESPERA).until(
            EC.presence_of_element_located((By.CLASS_NAME, CLASE_CONTENEDOR_ITEM))
        )
        console.print("[green]✅ Lista de pendientes encontrada.[/green]")
    except TimeoutException:
        console.print(
            f"[yellow]⚠️  En {SEGUNDOS_ESPERA} segundos no apareció ningún elemento "
            f"con la clase '{CLASE_CONTENEDOR_ITEM}'.[/yellow]"
        )
        console.print(
            "[yellow]   Revisa CLASE_CONTENEDOR_ITEM y URL_OBJETIVO en src/config.py "
            "(usa F12 + Ctrl+Shift+C). Seguimos con el HTML que haya.[/yellow]"
        )
    except InvalidSelectorException:
        console.print(
            f"[yellow]⚠️  '{CLASE_CONTENEDOR_ITEM}' no es una clase válida. "
            "¿Tiene espacios o un punto delante? Pon UNA sola clase, sin punto.[/yellow]"
        )

    return driver.page_source
