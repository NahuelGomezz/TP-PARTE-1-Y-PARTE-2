import json


def cargar_json(nombre_archivo: str) -> list:
    """Carga un archivo JSON y devuelve su contenido como lista de diccionarios.

    Args:
        nombre_archivo (str): Ruta del archivo JSON a cargar.

    Returns:
        list: Lista de diccionarios con el contenido del archivo.
              Devuelve lista vacía si el archivo no existe o está vacío.
    """
    archivo = open(nombre_archivo, "r", encoding="utf-8")
    contenido = archivo.read()
    archivo.close()

    if len(contenido.strip()) == 0:
        return []

    return json.loads(contenido)


def guardar_json(nombre_archivo: str, datos: list) -> bool:
    """Guarda una lista de diccionarios en un archivo JSON.

    Args:
        nombre_archivo (str): Ruta del archivo JSON destino.
        datos (list): Lista de diccionarios a guardar.

    Returns:
        bool: True si se guardó correctamente.
    """
    archivo = open(nombre_archivo, "w", encoding="utf-8")
    archivo.write(json.dumps(datos, indent=4, ensure_ascii=False))
    archivo.close()
    return True
