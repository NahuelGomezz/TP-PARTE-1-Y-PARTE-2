import Inputs as I
from Prints import (
    mostrar_menu_jugador,
    mostrar_menu_desarrolladora,
    mostrar_menu_administrador
)
from Funciones import (
    #Jugador
    ver_perfil_jugador,
    explorar_catalogo,
    ver_historial_jugador,
    ver_logros_jugador,
    cambiar_contrasenia_jugador,
    #Desarrolladora
    ver_datos_desarrolladora,
    publicar_juego,
    ver_ventas_desarrolladora,
    ver_juegos_publicados,
    actualizar_precio_juego,
    #Administrador
    crear_usuario,
    borrar_usuario,
    ver_informacion_sistema,
    ver_lista_usuarios,
    suspender_usuario,
)


def ejecutar_menu_jugador() -> None:
    """Ejecuta el menu del rol Jugador en un bucle hasta que elija salir."""
    while True:
        mostrar_menu_jugador()
        opcion = I.ingresar_opcion_menu(1, 6)

        if opcion == 1:
            ver_perfil_jugador()
        elif opcion == 2:
            explorar_catalogo()
        elif opcion == 3:
            ver_historial_jugador()
        elif opcion == 4:
            ver_logros_jugador()
        elif opcion == 5:
            cambiar_contrasenia_jugador()
        elif opcion == 6:
            print("\nCerraste sesion")
            break


def ejecutar_menu_desarrolladora() -> None:
    """Ejecuta el menu del rol Desarrolladora en un bucle hasta que elija salir."""
    while True:
        mostrar_menu_desarrolladora()
        opcion = I.ingresar_opcion_menu(1, 6)

        if opcion == 1:
            ver_datos_desarrolladora()
        elif opcion == 2:
            publicar_juego()
        elif opcion == 3:
            ver_ventas_desarrolladora()
        elif opcion == 4:
            ver_juegos_publicados()
        elif opcion == 5:
            actualizar_precio_juego()
        elif opcion == 6:
            print("\nCerraste sesion")
            break


def ejecutar_menu_administrador() -> None:
    """Ejecuta el menu del rol Administrador en un bucle hasta que elija salir."""
    while True:
        mostrar_menu_administrador()
        opcion = I.ingresar_opcion_menu(1, 6)

        if opcion == 1:
            crear_usuario()
        elif opcion == 2:
            borrar_usuario()
        elif opcion == 3:
            ver_informacion_sistema()
        elif opcion == 4:
            ver_lista_usuarios()
        elif opcion == 5:
            suspender_usuario()
        elif opcion == 6:
            print("\nCerraste sesion")
            break


def ejecutar_menu_por_rol(rol: str) -> None:
    """Redirige al menu correspondiente segun el rol del usuario.

    Args:
        rol (str): Rol del usuario ("jugador", "desarrolladora" o "administrador").
    """
    if rol == "jugador":
        ejecutar_menu_jugador()
    elif rol == "desarrolladora":
        ejecutar_menu_desarrolladora()
    elif rol == "administrador":
        ejecutar_menu_administrador()