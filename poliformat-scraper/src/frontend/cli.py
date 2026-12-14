"""
Frontend de consola: muestra los pendientes en una tabla bonita con rich.
"""

from rich.console import Console
from rich.table import Table

console = Console()


def mostrar_tabla_pendientes(items: list[dict[str, str]], ruta_json: str) -> None:
    """Pinta una tabla con Asignatura, Tarea/Examen y Fecha límite."""
    console.print()

    if not items:
        console.print(
            "[bold yellow]⚠️  No se ha encontrado ningún pendiente.[/bold yellow]\n"
            "[yellow]   Posibles causas:\n"
            "   • Las clases de src/config.py aún tienen el texto PON_AQUI_...\n"
            "   • La URL_OBJETIVO no es la página donde están las tareas.\n"
            "   • ¡O de verdad no tienes nada pendiente! 🎉[/yellow]"
        )
        console.print(f"[dim]JSON guardado igualmente en: {ruta_json}[/dim]")
        return

    tabla = Table(
        title=f"📚 Pendientes en PoliformaT ({len(items)})",
        show_lines=True,
        header_style="bold magenta",
    )
    tabla.add_column("Asignatura", style="cyan", no_wrap=True)
    tabla.add_column("Tarea/Examen", style="white")
    tabla.add_column("Fecha límite", style="bold red", no_wrap=True)

    for item in items:
        tabla.add_row(
            item.get("asignatura", "General"),
            item.get("titulo", "Sin título"),
            item.get("fecha", "Sin fecha"),
        )

    console.print(tabla)
    console.print(f"[green]💾 Datos guardados en:[/green] [bold]{ruta_json}[/bold]")
