#FUNCIONES PARTE 1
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
    print("3. Ver mi biblioteca")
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
    print("3. Ver ranking de juegos")
    print("4. Ver informacion del sistema")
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


#FUNCIONES PARTE 2 

def mostrar_compra(compra: dict) -> None:
    """Muestra los datos de una compra de la biblioteca del jugador.

    Args:
        compra (dict): Diccionario con los datos de la compra.
    """
    print(f"Juego        : {compra['juego']}")
    print(f"Desarrolladora: {compra['desarrolladora']}")
    print(f"Precio       : ${compra['precio']}")
    print(f"Metodo pago  : {compra['metodo_pago']}")
    print(f"Fecha        : {compra['fecha']}")
    mostrar_separador()


def mostrar_juego_ranking(posicion: int, juego: dict) -> None:
    """Muestra un juego en el ranking con su posicion.

    Args:
        posicion (int): Numero de posicion en el ranking.
        juego (dict): Diccionario con los datos del juego.
    """
    print(f"  {posicion}. {juego['nombre']:<25} | Desarrolladora: {juego['desarrolladora']:<15} | Copias: {juego['copias_vendidas']:<6} | Precio: ${juego['precio']}")


def mostrar_matriz_ventas(matriz: list, juegos_dev: list) -> None:
    """Muestra la matriz de ventas de una desarrolladora en formato tabular.

    Args:
        matriz (list): Matriz de ventas [[precio, copias, ingreso], ...].
        juegos_dev (list): Lista de juegos de esa desarrolladora (para los nombres).
    """
    print(f"\n  {'Juego':<22} {'Precio':>10} {'Copias':>8} {'Ingreso Total':>15}")
    mostrar_separador()
    for i in range(len(matriz)):
        nombre = juegos_dev[i]["nombre"]
        precio = matriz[i][0]
        copias = matriz[i][1]
        ingreso = matriz[i][2]
        print(f"  {nombre:<22} {precio:>10.2f} {copias:>8} {ingreso:>15.2f}")
    mostrar_separador()


def mostrar_usuario_simple(numero: int, usuario: dict) -> None:
    """Muestra datos basicos de un usuario (sin contraseña).

    Args:
        numero (int): Numero de fila.
        usuario (dict): Diccionario del usuario.
    """
    print(f"{numero}. Usuario: {usuario['usuario']:<15} | Rol: {usuario['rol'].upper()}")