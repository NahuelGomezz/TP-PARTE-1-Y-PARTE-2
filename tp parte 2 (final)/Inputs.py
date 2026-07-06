# ============================================================
#  Inputs.py  -  Funciones de validación e ingreso de datos
#  Parte 1: todas las funciones originales sin cambios
#  Parte 2: se agrega ingresar_confirmacion
# ============================================================


def ingresar_texto_minimo(mensaje: str, mensaje_error: str, minimo: int) -> str:
    """Pide un texto al usuario validando que tenga al menos una cantidad minima de caracteres.

    Args:
        mensaje (str): Mensaje que se muestra al usuario.
        mensaje_error (str): Mensaje de error si no cumple la condicion.
        minimo (int): Cantidad minima de caracteres requerida.

    Returns:
        str: Texto valido ingresado por el usuario.
    """
    texto = input(mensaje)

    while len(texto) < minimo:
        print(mensaje_error)
        texto = input(mensaje)

    return texto


def ingresar_usuario(mensaje: str) -> str:
    """Pide un nombre de usuario validando que tenga al menos 3 caracteres.

    Args:
        mensaje (str): Mensaje que se muestra al usuario.

    Returns:
        str: Nombre de usuario valido.
    """
    return ingresar_texto_minimo(
        mensaje,
        "Error: El nombre de usuario debe tener al menos 3 caracteres.",
        3
    )


def ingresar_contrasenia(mensaje: str) -> str:
    """Pide una contrasenia validando que tenga al menos 6 caracteres.

    Args:
        mensaje (str): Mensaje que se muestra al usuario.

    Returns:
        str: Contrasenia valida.
    """
    return ingresar_texto_minimo(
        mensaje,
        "Error: La contraseña debe tener al menos 6 caracteres.",
        6
    )


def ingresar_precio(mensaje: str) -> float:
    """Pide un precio validando que sea mayor a 0.

    Args:
        mensaje (str): Mensaje que se muestra al usuario.

    Returns:
        float: Precio valido mayor a 0.
    """
    precio_str = input(mensaje)
    es_valido = False

    while es_valido == False:
        try_precio = 0.0
        es_numero = True

        if len(precio_str) == 0:
            es_numero = False
        else:
            punto_encontrado = False
            for i in range(len(precio_str)):
                ascii_car = ord(precio_str[i])
                if precio_str[i] == "." and punto_encontrado == False:
                    punto_encontrado = True
                elif ascii_car < 48 or ascii_car > 57:
                    es_numero = False
                    break

        if es_numero:
            try_precio = float(precio_str)
            if try_precio > 0:
                es_valido = True
            else:
                print("Error: El precio debe ser mayor a 0.")
                precio_str = input(mensaje)
        else:
            print("Error: Ingrese un numero valido mayor a 0.")
            precio_str = input(mensaje)

    return float(precio_str)


def ingresar_opcion_menu(minimo: int, maximo: int) -> int:
    """Pide una opcion de menu validando que sea un numero en el rango dado.

    Args:
        minimo (int): Valor minimo aceptado.
        maximo (int): Valor maximo aceptado.

    Returns:
        int: Opcion valida ingresada.
    """
    entrada = input(f"Seleccione una opcion ({minimo}-{maximo}): ")
    es_valido = False

    while es_valido == False:
        es_numero = True

        if len(entrada) == 0:
            es_numero = False
        else:
            for i in range(len(entrada)):
                ascii_car = ord(entrada[i])
                if ascii_car < 48 or ascii_car > 57:
                    es_numero = False
                    break

        if es_numero:
            opcion = int(entrada)
            if opcion >= minimo and opcion <= maximo:
                es_valido = True
            else:
                print(f"Error: Ingrese un numero entre {minimo} y {maximo}.")
                entrada = input(f"Seleccione una opcion ({minimo}-{maximo}): ")
        else:
            print(f"Error: Ingrese un numero entre {minimo} y {maximo}.")
            entrada = input(f"Seleccione una opcion ({minimo}-{maximo}): ")

    return int(entrada)


def ingresar_rol() -> str:
    """Pide el rol del nuevo usuario validando que sea jugador o desarrolladora.

    Returns:
        str: Rol valido ingresado.
    """
    print("  Roles disponibles:")
    print("  1. Jugador")
    print("  2. Desarrolladora")

    opcion = ingresar_opcion_menu(1, 2)

    if opcion == 1:
        rol = "jugador"
    else:
        rol = "desarrolladora"

    return rol


def ingresar_confirmacion(mensaje: str) -> bool:
    """Pide confirmacion s/n al usuario. Devuelve True si confirma.

    Args:
        mensaje (str): Pregunta a mostrar antes de s/n.

    Returns:
        bool: True si el usuario confirma, False si cancela.
    """
    entrada = input(f"{mensaje} (s/n): ")

    while entrada != "s" and entrada != "S" and entrada != "n" and entrada != "N":
        print("Error: Ingrese 's' para confirmar o 'n' para cancelar.")
        entrada = input(f"{mensaje} (s/n): ")

    return entrada == "s" or entrada == "S"
