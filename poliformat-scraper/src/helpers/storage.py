"""
Storage: guarda los pendientes en un archivo JSON para poder usarlos
después (por ejemplo, como entrada para una IA en las clases 5 + 6).
"""

import json
import os
from datetime import datetime


def guardar_en_json(
    items: list[dict[str, str]], ruta_archivo: str = "data/pendientes.json"
) -> str:
    """Guarda los items en JSON (creando la carpeta si hace falta) y devuelve la ruta."""
    carpeta = os.path.dirname(ruta_archivo)
    if carpeta:
        os.makedirs(carpeta, exist_ok=True)

    datos = {
        "ultima_actualizacion": datetime.now().isoformat(timespec="seconds"),
        "total_pendientes": len(items),
        "items": items,
    }

    with open(ruta_archivo, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)

    return ruta_archivo
