def mostrar_presentacion() -> None:
    """Muestra la presentacion del sistema al iniciar el programa."""
    print("\n" + "=" * 55)
    print("ESTIM - TU PLATAFORMA DE VIDEOJUEGOS")
    print("=" * 55)
    print("Sistema de gestion de videojuegos online")
    print("Conectamos jugadores y desarrolladoras")
    print("OBJETIVO: Brindar una experiencia de compra, publicacion y administracion de videojuegos")
    print("=" * 55)


def mostrar_menu_jugador() -> None:
    """Muestra el menu de opciones del rol Jugador."""
    print("\n" + "=" * 40)
    print("MENU - JUGADOR")
    print("=" * 40)
    print("1. Ver perfil")
    print("2. Explorar catalogo")
    print("3. Ver historial de compras")
    print("4. Ver logros")
    print("5. Cambiar contraseña")
    print("6. Salir")
    print("=" * 40)


def mostrar_menu_desarrolladora() -> None:
    """Muestra el menu de opciones del rol Desarrolladora."""
    print("\n" + "=" * 40)
    print("MENU - DESARROLLADORA")
    print("=" * 40)
    print("1. Ver datos del estudio")
    print("2. Publicar juego")
    print("3. Ver ventas")
    print("4. Ver juegos publicados")
    print("5. Actualizar precio de un juego")
    print("6. Salir")
    print("=" * 40)


def mostrar_menu_administrador() -> None:
    """Muestra el menu de opciones del rol Administrador."""
    print("\n" + "=" * 40)
    print("MENU - ADMINISTRADOR")
    print("=" * 40)
    print("1. Crear usuario")
    print("2. Borrar usuario")
    print("3. Ver informacion del sistema")
    print("4. Ver lista de usuarios")
    print("5. Suspender usuario")
    print("6. Salir")
    print("=" * 40)


def mostrar_encabezado(titulo: str) -> None:
    """Muestra un encabezado formateado para cada seccion.

    Args:
        titulo (str): Titulo de la seccion.
    """
    print("\n" + "-" * 45)
    print(f"{titulo}")
    print("-" * 45)


def mostrar_separador() -> None:
    """Muestra una linea separadora simple."""
    print("-" * 45)