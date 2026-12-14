"""
Parser: convierte el HTML (texto enorme) en una lista de diccionarios
limpios, uno por cada tarea/examen.
"""

from bs4 import BeautifulSoup, Tag

from src.config import (
    CLASE_ASIGNATURA,
    CLASE_CONTENEDOR_ITEM,
    CLASE_FECHA,
    CLASE_TITULO,
)


def _texto_de(fila: Tag, clase: str, por_defecto: str) -> str:
    """Busca dentro de la fila la caja con esa clase y devuelve su texto limpio."""
    elemento = fila.find(class_=clase)
    if elemento is None:
        return por_defecto
    texto = elemento.get_text(strip=True)
    return texto if texto else por_defecto


def parsear_elementos(html: str) -> list[dict[str, str]]:
    """Extrae título, asignatura y fecha de cada fila de pendientes."""
    sopa = BeautifulSoup(html, "html.parser")
    filas = sopa.find_all(class_=CLASE_CONTENEDOR_ITEM)

    items: list[dict[str, str]] = []
    for fila in filas:
        items.append(
            {
                "titulo": _texto_de(fila, CLASE_TITULO, "Sin título"),
                "asignatura": _texto_de(fila, CLASE_ASIGNATURA, "General"),
                "fecha": _texto_de(fila, CLASE_FECHA, "Sin fecha"),
            }
        )

    return items
