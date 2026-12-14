"""
Autenticación: abre Chrome con un perfil propio y espera a que el
alumno inicie sesión a mano (usuario + contraseña + 2FA en el móvil).

¿Por qué un perfil persistente?
  Chrome guarda las cookies de sesión dentro de la carpeta ./chrome_profile.
  Así, la próxima vez que ejecutes el programa probablemente ya estés
  dentro de PoliformaT y no tengas que repetir el 2FA.
  (Esa carpeta está en .gitignore: ¡nunca la subas a GitHub!)
"""

import os

from rich.console import Console
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from src.config import URL_LOGIN

# Ruta absoluta a ./chrome_profile (Chrome funciona mejor con rutas absolutas).
CARPETA_PERFIL: str = os.path.abspath("./chrome_profile")

console = Console()


def iniciar_navegador_con_sesion() -> webdriver.Chrome:
    """Abre Chrome maximizado con perfil persistente y espera al login manual."""
    opciones = Options()
    opciones.add_argument("--start-maximized")
    opciones.add_argument(f"--user-data-dir={CARPETA_PERFIL}")

    console.print("[cyan]🚀 Abriendo Chrome...[/cyan]")
    # Selenium Manager descarga automáticamente el chromedriver adecuado.
    driver = webdriver.Chrome(options=opciones)
    driver.maximize_window()
    driver.get(URL_LOGIN)

    console.print()
    console.print("[bold green]🔐 PASO MANUAL:[/bold green]")
    console.print("   1. En la ventana de Chrome, inicia sesión con tu usuario UPV.")
    console.print("   2. Acepta la notificación del 2FA en tu móvil.")
    console.print("   3. Espera a ver tus asignaturas en PoliformaT.")
    console.print(
        "   (Si ya ves tus asignaturas es que la sesión se guardó de otra vez. ¡Genial!)"
    )
    console.print()
    input("👉 Cuando veas tus asignaturas, vuelve aquí y pulsa ENTER... ")

    return driver
