import Inputs as I
from Prints import mostrar_encabezado, mostrar_separador
from Datos import (
    USUARIOS, PERFIL_JUGADOR, HISTORIAL_JUGADOR, LOGROS_JUGADOR,
    PERFIL_DESARROLLADORA, CATALOGO, JUEGOS_DESARROLLADORA,
    METODOS_PAGO, INTEGRANTES
)



#LOGIN
def iniciar_sesion() -> str:
    """Solicita usuario y contrasenia y verifica contra los usuarios predefinidos.
    Valida que el usuario tenga al menos 3 caracteres y la contraseña al menos 6.
    Si los datos no coinciden con ningun usuario, vuelve a pedir.

    Returns:
        str: El rol del usuario que inicio sesion ("jugador", "desarrolladora" o "administrador").
    """
    mostrar_encabezado("INICIO DE SESION")

    usuario = I.ingresar_usuario("Usuario: ")
    contrasenia = I.ingresar_contrasenia("Contrasenia: ")

    rol_encontrado = ""

    while rol_encontrado == "":
        for i in range(len(USUARIOS)):
            if USUARIOS[i]["usuario"] == usuario and USUARIOS[i]["contrasenia"] == contrasenia:
                rol_encontrado = USUARIOS[i]["rol"]
                break

        if rol_encontrado == "":
            print("\nError: Usuario o contraseña incorrectos. Intente nuevamente")
            usuario = I.ingresar_usuario("  Usuario: ")
            contrasenia = I.ingresar_contrasenia("  Contrasenia: ")

    print(f"\n  Bienvenido/a, {usuario}! Rol: {rol_encontrado.upper()}")
    return rol_encontrado


# OPCIONES DEL JUGADOR
def ver_perfil_jugador() -> None:
    """Muestra los datos del perfil del jugador (hardcodeados).
    Incluye 4 datos de tipo str y 3 datos de tipo int.
    """
    mostrar_encabezado("PERFIL DEL JUGADOR")
    print(f"Nombre        : {PERFIL_JUGADOR['nombre']}")
    print(f"Usuario       : {PERFIL_JUGADOR['usuario']}")
    print(f"Pais          : {PERFIL_JUGADOR['pais']}")
    print(f"Rango         : {PERFIL_JUGADOR['rango']}")
    print(f"Nivel         : {PERFIL_JUGADOR['nivel']}")
    print(f"Horas jugadas : {PERFIL_JUGADOR['horas_jugadas']}")
    print(f"Logros        : {PERFIL_JUGADOR['logros']}")
    mostrar_separador()


def explorar_catalogo() -> None:
    """Permite al jugador buscar juegos por empresa desarrolladora,
    elegir un juego del catalogo y seleccionar un metodo de pago.
    Si elige la opcion 0 (Ninguno) cancela la operacion.
    """
    mostrar_encabezado("EXPLORAR CATALOGO")

    empresa = I.ingresar_texto_minimo(
        "Ingrese el nombre de la empresa desarrolladora: ",
        "Error: El nombre debe tener al menos 3 caracteres.",
        3
    )

    #Buscar la empresa en el catalogo
    empresa_encontrada = ""
    for clave in CATALOGO:
        if clave == empresa:
            empresa_encontrada = clave
            break

    if empresa_encontrada == "":
        print(f"\nNo se encontraron juegos de '{empresa}'.")
        print("Empresas disponibles:")
        for clave in CATALOGO:
            print(f"- {clave}")
        return

    # Mostrar juegos de esa empresa
    juegos = CATALOGO[empresa_encontrada]
    print(f"\nJuegos de {empresa_encontrada}:")
    for i in range(len(juegos)):
        print(f"{i + 1}. {juegos[i]['titulo']:<30} ${juegos[i]['precio']}")

    opcion_juego = I.ingresar_opcion_menu(1, len(juegos))
    juego_elegido = juegos[opcion_juego - 1]
    print(f"\n  Seleccionaste: {juego_elegido['titulo']} - ${juego_elegido['precio']}")

    #Submenu de métodos de pago
    print("\nMetodos de pago:")
    for i in range(len(METODOS_PAGO)):
        print(f"{i + 1}. {METODOS_PAGO[i]}")
    print("0. Cancelar operacion")

    opcion_pago = I.ingresar_opcion_menu(0, len(METODOS_PAGO))

    if opcion_pago == 0:
        print("\nOperacion cancelada.")
        return

    metodo_elegido = METODOS_PAGO[opcion_pago - 1]
    precio_total = juego_elegido["precio"]

    print("CONFIRMACION DE COMPRA")
    print(f"Juego   : {juego_elegido['titulo']:<27}")
    print(f"Metodo  : {metodo_elegido:<27}")
    print(f"Total   : ${precio_total:<26}")
    print("Compra realizada con exito!")


def ver_historial_jugador() -> None:
    """Muestra el historial de juegos comprados por el jugador (hardcodeado)."""
    mostrar_encabezado("HISTORIAL DE COMPRAS")

    if len(HISTORIAL_JUGADOR) == 0:
        print("  No hay compras registradas.")
        return

    total = 0
    print(f"  {'#':<4} {'Titulo':<25} {'Empresa':<20} {'Precio'}")
    mostrar_separador()
    for i in range(len(HISTORIAL_JUGADOR)):
        juego = HISTORIAL_JUGADOR[i]
        print(f"  {i + 1:<4} {juego['titulo']:<25} {juego['empresa']:<20} ${juego['precio']}")
        total += juego["precio"]

    mostrar_separador()
    print(f"  Total gastado: ${total}")


def ver_logros_jugador() -> None:
    """Muestra los logros obtenidos por el jugador (hardcodeados)."""
    mostrar_encabezado("MIS LOGROS")

    cantidad = len(LOGROS_JUGADOR)
    print(f"  Logros obtenidos: {cantidad}\n")

    for i in range(cantidad):
        logro = LOGROS_JUGADOR[i]
        print(f"{logro['nombre']}")
        print(f"{logro['descripcion']}")
        print()


def cambiar_contrasenia_jugador() -> None:
    """Permite al jugador cambiar su contraseña.
    Solicita la contraseña actual, la nueva y su confirmacion.
    Simula el cambio mostrando un mensaje de exito.
    """
    mostrar_encabezado("CAMBIAR CONTRASENIA")

    contrasenia_actual = I.ingresar_contrasenia("Ingrese su contraseña actual: ")

    # Verificar que la contrasenia actual sea correcta
    contrasenia_correcta = ""
    for i in range(len(USUARIOS)):
        if USUARIOS[i]["usuario"] == "player01":
            contrasenia_correcta = USUARIOS[i]["contrasenia"]
            break

    if contrasenia_actual != contrasenia_correcta:
        print("\nError: La contraseña actual es incorrecta.")
        return

    nueva = I.ingresar_contrasenia("Ingrese la nueva contraseña: ")
    confirmacion = I.ingresar_contrasenia("Confirme la nueva contraseña: ")

    if nueva != confirmacion:
        print("\nError: Las contraseñas no coinciden.")
        return

    print("\nContraseña actualizada correctamente.")


# OPCIONES DE LA DESARROLLADORA
def ver_datos_desarrolladora() -> None:
    """Muestra los datos del estudio desarrollador (hardcodeados).
    Incluye 3 datos de tipo str y 3 datos de tipo int.
    """
    mostrar_encabezado("DATOS DEL ESTUDIO")
    print(f"Nombre del estudio  : {PERFIL_DESARROLLADORA['nombre_estudio']}")
    print(f"Pais                : {PERFIL_DESARROLLADORA['pais']}")
    print(f"Genero principal    : {PERFIL_DESARROLLADORA['genero_principal']}")
    print(f"Juegos publicados   : {PERFIL_DESARROLLADORA['juegos_publicados']}")
    print(f"Empleados           : {PERFIL_DESARROLLADORA['empleados']}")
    print(f"Año de fundacion   : {PERFIL_DESARROLLADORA['anio_fundacion']}")
    mostrar_separador()


def publicar_juego() -> None:
    """Solicita el nombre y precio de un nuevo juego y simula su publicacion.
    Valida que el precio sea mayor a 0.
    """
    mostrar_encabezado("PUBLICAR JUEGO")

    nombre_juego = I.ingresar_texto_minimo(
        "Nombre del videojuego: ",
        "Error: El nombre debe tener al menos 3 caracteres.",
        3
    )

    precio = I.ingresar_precio("Precio del juego ($): ")

    print(f"\nPublicando '{nombre_juego}'...")
    print(f"Precio establecido: ${precio}")
    print(f"\n El juego '{nombre_juego}' fue publicado exitosamente en la plataforma!")


def ver_ventas_desarrolladora() -> None:
    """Simula la visualizacion de ventas del mes con informacion ficticia."""
    mostrar_encabezado("VENTAS DEL MES")
    print("Resumen de ventas - Junio 2026")
    mostrar_separador()
    print("Ventas del mes    : 120 copias vendidas.")
    print("Ingresos totales  : $298.800")
    print("Juego mas vendido : Lost Echoes (58 copias)")
    print("Tendencia         : +15% respecto al mes anterior")
    mostrar_separador()


def ver_juegos_publicados() -> None:
    """Muestra la lista de juegos publicados por la desarrolladora
    con su precio y cantidad de ventas.
    """
    mostrar_encabezado("MIS JUEGOS PUBLICADOS")

    print(f"  {'#':<4} {'Titulo':<20} {'Precio':<12} {'Ventas'}")
    mostrar_separador()

    for i in range(len(JUEGOS_DESARROLLADORA)):
        juego = JUEGOS_DESARROLLADORA[i]
        print(f"{i + 1:<4} {juego['titulo']:<20} ${juego['precio']:<11} {juego['ventas']} copias")

    mostrar_separador()


def actualizar_precio_juego() -> None:
    """Permite a la desarrolladora actualizar el precio de uno de sus juegos.
    Muestra la lista, pide cual actualizar y el nuevo precio.
    Simula la actualizacion mostrando confirmacion.
    """
    mostrar_encabezado("ACTUALIZAR PRECIO DE JUEGO")

    print("  Juegos disponibles:")
    for i in range(len(JUEGOS_DESARROLLADORA)):
        print(f"{i + 1}. {JUEGOS_DESARROLLADORA[i]['titulo']:<20} ${JUEGOS_DESARROLLADORA[i]['precio']}")

    opcion = I.ingresar_opcion_menu(1, len(JUEGOS_DESARROLLADORA))
    juego_elegido = JUEGOS_DESARROLLADORA[opcion - 1]

    print(f"\nJuego seleccionado: {juego_elegido['titulo']}")
    print(f"Precio actual: ${juego_elegido['precio']}")

    nuevo_precio = I.ingresar_precio("Nuevo precio ($): ")

    JUEGOS_DESARROLLADORA[opcion - 1]["precio"] = nuevo_precio

    print(f"\nPrecio de '{juego_elegido['titulo']}' actualizado a ${nuevo_precio}")


# OPCIONES DEL ADMINISTRADOR

def crear_usuario() -> None:
    """Solicita y valida los datos para crear un nuevo usuario.
    Pide usuario, contrasenia, rol y los datos correspondientes al rol.
    Simula la creacion mostrando confirmacion.
    """
    mostrar_encabezado("CREAR USUARIO")

    nuevo_usuario = I.ingresar_usuario("  Nombre de usuario: ")
    nueva_contrasenia = I.ingresar_contrasenia("  Contrasenia: ")
    rol = I.ingresar_rol()

    print(f"\nIngrese los datos del nuevo {rol}:")

    if rol == "jugador":
        nombre = I.ingresar_texto_minimo("Nombre completo: ", "  Error: minimo 3 caracteres.", 3)
        pais = I.ingresar_texto_minimo("Pais: ", "  Error: minimo 3 caracteres.", 3)
        print(f"\nJugador '{nuevo_usuario}' creado exitosamente.")
        print(f"Nombre : {nombre}")
        print(f"Pais   : {pais}")
        print(f"Rol    : {rol.upper()}")

    else:
        nombre_estudio = I.ingresar_texto_minimo("  Nombre del estudio: ", "  Error: minimo 3 caracteres.", 3)
        pais = I.ingresar_texto_minimo("Pais: ", "  Error: minimo 3 caracteres.", 3)
        print(f"\nDesarrolladora '{nuevo_usuario}' creada exitosamente.")
        print(f"Estudio: {nombre_estudio}")
        print(f"Pais   : {pais}")
        print(f"Rol    : {rol.upper()}")


def borrar_usuario() -> None:
    """Solicita el nombre de un usuario y simula su eliminacion.
    No borra nada realmente, solo muestra un mensaje de confirmacion.
    """
    mostrar_encabezado("BORRAR USUARIO")

    usuario = I.ingresar_usuario("Nombre de usuario a eliminar: ")

    print(f"\nProcesando eliminacion de '{usuario}'")
    print(f"El usuario '{usuario}' fue eliminado del sistema correctamente.")


def ver_informacion_sistema() -> None:
    """Muestra informacion general del sistema: descripcion, integrantes del grupo
    y tipos de usuario disponibles.
    """
    mostrar_encabezado("INFORMACION DEL SISTEMA")
    print("ESTIM - TU PLATAFORMA DE VIDEOJUEGOS")
    print()
    print("  ¿Para que sirve?")
    print("  Es una plataforma de gestion de videojuegos online")
    print("  que permite a jugadores comprar juegos, a desarrolladoras")
    print("  publicar sus titulos y a administradores gestionar usuarios.")
    print()
    print("  ¿Que problema resuelve?")
    print("  Centraliza en un solo sistema la interaccion entre")
    print("  jugadores, estudios de desarrollo y administradores,")
    print("  simplificando la compra, publicacion y gestion de contenido.")
    print()
    print("  Tipos de usuario:")
    print("  - Jugador      : Puede comprar juegos y ver su perfil.")
    print("  - Desarrolladora: Puede publicar juegos y ver ventas.")
    print("  - Administrador : Gestiona usuarios y el sistema.")
    print()
    print("Integrantes del grupo:")
    for i in range(len(INTEGRANTES)):
        print(f"  {i + 1}. {INTEGRANTES[i]}")
    mostrar_separador()


def ver_lista_usuarios() -> None:
    """Muestra la lista de todos los usuarios registrados en el sistema
    con su nombre de usuario y rol.
    """
    mostrar_encabezado("LISTA DE USUARIOS")

    print(f"{'#':<4} {'Usuario':<20} {'Rol'}")
    mostrar_separador()

    for i in range(len(USUARIOS)):
        print(f"  {i + 1:<4} {USUARIOS[i]['usuario']:<20} {USUARIOS[i]['rol'].upper()}")

    mostrar_separador()
    print(f"  Total de usuarios: {len(USUARIOS)}")


def suspender_usuario() -> None:
    """Solicita el nombre de un usuario y simula su suspension.
    No realiza ninguna accion real, solo muestra confirmacion.
    """
    mostrar_encabezado("SUSPENDER USUARIO")

    usuario = I.ingresar_usuario("Nombre de usuario a suspender: ")


    encontrado = False
    for i in range(len(USUARIOS)):
        if USUARIOS[i]["usuario"] == usuario:
            encontrado = True
            break

    if encontrado == False:
        print(f"\n  Error: El usuario '{usuario}' no existe en el sistema.")
        return

    print(f"\nProcesando suspension de '{usuario}'")
    print(f"El usuario '{usuario}' fue suspendido correctamente.")
    print("El usuario no podra iniciar sesion hasta ser reactivado.")