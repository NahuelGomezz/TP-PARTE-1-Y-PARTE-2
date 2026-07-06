import Inputs as I
from Prints import (
    mostrar_menu_jugador,
    mostrar_menu_desarrolladora,
    mostrar_menu_administrador
)
from Funciones import (
    # Jugador
    ver_perfil_jugador,
    explorar_catalogo,
    ver_biblioteca_jugador,
    ver_logros_jugador,
    cambiar_contrasenia_jugador,
    # Desarrolladora
    ver_datos_desarrolladora,
    publicar_juego_menu,
    ver_ventas_desarrolladora,
    ver_juegos_publicados,
    actualizar_precio_juego,
    # Administrador
    crear_usuario,
    borrar_usuario,
    ver_ranking_juegos,
    ver_informacion_sistema,
    suspender_usuario,
)


def ejecutar_menu_jugador(usuarios: list, juegos: list, compras: list, usuario_actual: str) -> tuple:
    """Ejecuta el menu del rol Jugador en un bucle hasta que elija salir.

    Args:
        usuarios (list): Lista de usuarios cargada desde JSON.
        juegos (list): Lista de juegos cargada desde JSON.
        compras (list): Lista de compras cargada desde JSON.
        usuario_actual (str): Nombre de usuario del jugador logueado.

    Returns:
        tuple: (usuarios, juegos, compras) actualizados.
    """
    while True:
        mostrar_menu_jugador()
        opcion = I.ingresar_opcion_menu(1, 6)

        if opcion == 1:
            ver_perfil_jugador(usuarios, usuario_actual)
        elif opcion == 2:
            juegos, compras = explorar_catalogo(juegos, compras, usuario_actual)
        elif opcion == 3:
            ver_biblioteca_jugador(compras, usuario_actual)
        elif opcion == 4:
            ver_logros_jugador()
        elif opcion == 5:
            usuarios = cambiar_contrasenia_jugador(usuarios, usuario_actual)
        elif opcion == 6:
            print("\n  Cerraste sesion")
            break

    return usuarios, juegos, compras


def ejecutar_menu_desarrolladora(usuarios: list, juegos: list, compras: list, usuario_actual: str) -> tuple:
    """Ejecuta el menu del rol Desarrolladora en un bucle hasta que elija salir.

    Args:
        usuarios (list): Lista de usuarios cargada desde JSON.
        juegos (list): Lista de juegos cargada desde JSON.
        compras (list): Lista de compras cargada desde JSON.
        usuario_actual (str): Nombre de usuario de la desarrolladora logueada.

    Returns:
        tuple: (usuarios, juegos, compras) actualizados.
    """
    while True:
        mostrar_menu_desarrolladora()
        opcion = I.ingresar_opcion_menu(1, 6)

        if opcion == 1:
            ver_datos_desarrolladora(usuarios, usuario_actual)
        elif opcion == 2:
            juegos = publicar_juego_menu(juegos, usuario_actual)
        elif opcion == 3:
            ver_ventas_desarrolladora(juegos, compras, usuario_actual)
        elif opcion == 4:
            ver_juegos_publicados(juegos, usuario_actual)
        elif opcion == 5:
            juegos = actualizar_precio_juego(juegos, usuario_actual)
        elif opcion == 6:
            print("\n  Cerraste sesion")
            break

    return usuarios, juegos, compras


def ejecutar_menu_administrador(usuarios: list, juegos: list, compras: list, eliminados: list, usuario_actual: str) -> tuple:
    """Ejecuta el menu del rol Administrador en un bucle hasta que elija salir.

    Args:
        usuarios (list): Lista de usuarios cargada desde JSON.
        juegos (list): Lista de juegos cargada desde JSON.
        compras (list): Lista de compras cargada desde JSON.
        eliminados (list): Lista de usuarios eliminados cargada desde JSON.
        usuario_actual (str): Nombre de usuario del administrador logueado.

    Returns:
        tuple: (usuarios, juegos, compras, eliminados) actualizados.
    """
    while True:
        mostrar_menu_administrador()
        opcion = I.ingresar_opcion_menu(1, 6)

        if opcion == 1:
            usuarios = crear_usuario(usuarios)
        elif opcion == 2:
            usuarios, eliminados = borrar_usuario(usuarios, eliminados)
        elif opcion == 3:
            ver_ranking_juegos(juegos)
        elif opcion == 4:
            ver_informacion_sistema(usuarios)
        elif opcion == 5:
            suspender_usuario(usuarios)
        elif opcion == 6:
            print("\n  Cerraste sesion")
            break

    return usuarios, juegos, compras, eliminados


def ejecutar_menu_por_rol(rol: str, usuarios: list, juegos: list, compras: list, eliminados: list, usuario_actual: str) -> tuple:
    """Redirige al menu correspondiente segun el rol del usuario.

    Args:
        rol (str): Rol del usuario ("jugador", "desarrolladora" o "administrador").
        usuarios (list): Lista de usuarios.
        juegos (list): Lista de juegos.
        compras (list): Lista de compras.
        eliminados (list): Lista de eliminados.
        usuario_actual (str): Nombre de usuario logueado.

    Returns:
        tuple: Todas las listas actualizadas.
    """
    if rol == "jugador":
        usuarios, juegos, compras = ejecutar_menu_jugador(usuarios, juegos, compras, usuario_actual)
    elif rol == "desarrolladora":
        usuarios, juegos, compras = ejecutar_menu_desarrolladora(usuarios, juegos, compras, usuario_actual)
    elif rol == "administrador":
        usuarios, juegos, compras, eliminados = ejecutar_menu_administrador(usuarios, juegos, compras, eliminados, usuario_actual)

    return usuarios, juegos, compras, eliminados
