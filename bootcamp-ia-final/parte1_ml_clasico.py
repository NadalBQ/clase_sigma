"""
PARTE 1 — Machine Learning clásico con scikit-learn
====================================================

Entrenamos un modelo (Random Forest) con datos de 15 estudiantes para
PREDECIR la nota final de un estudiante nuevo a partir de 4 números.

Ejecuta:  uv run parte1_ml_clasico.py
"""

import sys

import pandas as pd
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from sklearn.ensemble import RandomForestRegressor

RUTA_CSV = "datos_estudiantes.csv"

# Columnas de entrada (lo que el modelo "ve") y columna a predecir.
COLUMNAS_ENTRADA = [
    "horas_estudio_semana",
    "asistencia_porcentaje",
    "practicas_al_dia",
    "nota_media_anterior",
]
COLUMNA_OBJETIVO = "nota_final"

console = Console()


def pedir_numero(mensaje: str, minimo: float, maximo: float) -> float:
    """Pide un número por consola hasta que el alumno escriba uno válido."""
    while True:
        texto = console.input(f"[bold cyan]{mensaje}[/bold cyan] ").strip()
        try:
            valor = float(texto.replace(",", "."))  # admite 7,5 y 7.5
        except ValueError:
            console.print(f"[red]❌ '{texto}' no es un número. Inténtalo de nuevo.[/red]")
            continue
        if not minimo <= valor <= maximo:
            console.print(f"[red]❌ Debe estar entre {minimo:g} y {maximo:g}.[/red]")
            continue
        return valor


def main() -> None:
    console.print(Panel.fit("🤖 [bold]Parte 1: ML clásico (Random Forest)[/bold]"))

    # 1) Cargar datos
    try:
        datos = pd.read_csv(RUTA_CSV)
    except FileNotFoundError:
        console.print(f"[red]No encuentro '{RUTA_CSV}'. Ejecuta desde la carpeta del proyecto.[/red]")
        sys.exit(1)

    console.print(f"📊 Datos cargados: [bold]{len(datos)}[/bold] estudiantes.\n")

    X = datos[COLUMNAS_ENTRADA]
    y = datos[COLUMNA_OBJETIVO]

    # 2) Entrenar el modelo
    modelo = RandomForestRegressor(n_estimators=100, random_state=42)
    modelo.fit(X, y)
    console.print("[green]✅ Modelo entrenado (100 árboles de decisión).[/green]\n")

    # 3) Pedir los datos del alumno
    console.print("[bold]Introduce tus datos:[/bold]")
    horas = pedir_numero("⏱️  Horas de estudio a la semana (0-40):", 0, 40)
    asistencia = pedir_numero("🏫 Asistencia a clase en % (0-100):", 0, 100)
    practicas = pedir_numero("🧪 ¿Prácticas al día? (1 = sí, 0 = no):", 0, 1)
    nota_anterior = pedir_numero("📘 Nota media anterior (0-10):", 0, 10)

    # 4) Predecir (usamos un DataFrame con los mismos nombres de columna)
    nuevo_alumno = pd.DataFrame(
        [[horas, asistencia, practicas, nota_anterior]], columns=COLUMNAS_ENTRADA
    )
    prediccion = float(modelo.predict(nuevo_alumno)[0])
    prediccion = max(0.0, min(10.0, prediccion))

    color = "green" if prediccion >= 5 else "red"
    console.print()
    console.print(
        Panel.fit(
            f"[bold {color}]🎯 Nota final estimada: {prediccion:.2f} / 10[/bold {color}]",
            title="Predicción",
        )
    )

    # 5) ¿Qué ha mirado más el modelo?
    tabla = Table(title="Importancia de cada dato para el modelo")
    tabla.add_column("Variable", style="cyan")
    tabla.add_column("Importancia", justify="right")
    for nombre, importancia in sorted(
        zip(COLUMNAS_ENTRADA, modelo.feature_importances_), key=lambda par: -par[1]
    ):
        tabla.add_row(nombre, f"{importancia:.0%}")
    console.print(tabla)

    # 6) La limitación clave (puente hacia la Parte 2)
    console.print(
        Panel(
            "Este modelo [bold]solo entiende números[/bold]: 4 columnas de entrada y 1 de salida.\n"
            "No puede leer un PDF, ni entender tus apuntes, ni responder preguntas.\n"
            "Además solo ha aprendido de 15 alumnos, así que la predicción es orientativa.\n\n"
            "👉 Para trabajar con [bold]texto y documentos[/bold] necesitamos un modelo de lenguaje "
            "(LLM) como Gemini: lo vemos en la [bold]Parte 2[/bold].",
            title="💡 ¿Y si le paso mis apuntes?",
            border_style="yellow",
        )
    )


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        console.print("\n👋 Hasta luego.")
