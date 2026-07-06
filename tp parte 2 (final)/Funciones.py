import Inputs as I
from Prints import mostrar_encabezado, mostrar_separador, mostrar_compra, mostrar_juego_ranking, mostrar_matriz_ventas, mostrar_usuario_simple
from Datos import METODOS_PAGO, INTEGRANTES, LOGROS_JUGADOR
from Archivos import guardar_json


#FUNCIONES PURAS OBLIGATORIAS (Parte 2)

def buscar_usuario(usuarios: list, nombre: str) -> dict:
    """Busca un usuario por nombre de usuario en la lista.

    Args:
        usuarios (list): Lista de diccionarios de usuarios.
        nombre (str): Nombre de usuario a buscar.

    Returns:
        dict: Diccionario del usuario encontrado, o None si no existe.
    """
    encontrado = None
    for i in range(len(usuarios)):
        if usuarios[i]["usuario"] == nombre:
            encontrado = usuarios[i]
            break
    return encontrado


def filtrar_por_rol(usuarios: list, rol: str) -> list:
    """Filtra la lista de usuarios por rol.

    Args:
        usuarios (list): Lista de diccionarios de usuarios.
        rol (str): Rol a filtrar ("jugador", "desarrolladora", "administrador").

    Returns:
        list: Lista de usuarios que tienen ese rol.
    """
    resultado = []
    for i in range(len(usuarios)):
        if usuarios[i]["rol"] == rol:
            resultado.append(usuarios[i])
    return resultado


def filtrar_por_desarrolladora(juegos: list, nombre: str) -> list:
    """Filtra los juegos por nombre de usuario de la desarrolladora.

    Args:
        juegos (list): Lista de diccionarios de juegos.
        nombre (str): Nombre de usuario de la desarrolladora.

    Returns:
        list: Lista de juegos de esa desarrolladora.
    """
    resultado = []
    for i in range(len(juegos)):
        if juegos[i]["desarrolladora"] == nombre:
            resultado.append(juegos[i])
    return resultado


def buscar_juego(juegos: list, nombre: str) -> dict:
    """Busca un juego por nombre exacto en la lista.

    Args:
        juegos (list): Lista de diccionarios de juegos.
        nombre (str): Nombre del juego a buscar.

    Returns:
        dict: Diccionario del juego encontrado, o None si no existe.
    """
    encontrado = None
    for i in range(len(juegos)):
        if juegos[i]["nombre"] == nombre:
            encontrado = juegos[i]
            break
    return encontrado


def calcular_ventas(compras: list, desarrolladora: str) -> dict:
    """Calcula el total de copias e ingresos de una desarrolladora.

    Args:
        compras (list): Lista de diccionarios de compras.
        desarrolladora (str): Nombre de usuario de la desarrolladora.

    Returns:
        dict: Diccionario con 'total_copias' (int) e 'ingreso_total' (float).
    """
    total_copias = 0
    ingreso_total = 0.0

    for i in range(len(compras)):
        if compras[i]["desarrolladora"] == desarrolladora:
            total_copias = total_copias + 1
            ingreso_total = ingreso_total + compras[i]["precio"]

    return {"total_copias": total_copias, "ingreso_total": ingreso_total}


def obtener_biblioteca_jugador(compras: list, jugador: str) -> list:
    """Devuelve la lista de compras realizadas por un jugador.

    Args:
        compras (list): Lista de diccionarios de compras.
        jugador (str): Nombre de usuario del jugador.

    Returns:
        list: Lista de compras del jugador.
    """
    biblioteca = []
    for i in range(len(compras)):
        if compras[i]["jugador"] == jugador:
            biblioteca.append(compras[i])
    return biblioteca


def publicar_juego(juegos: list, nuevo_juego: dict) -> list:
    """Agrega un nuevo juego a la lista y devuelve la lista actualizada.

    Args:
        juegos (list): Lista actual de juegos.
        nuevo_juego (dict): Diccionario del juego a agregar.

    Returns:
        list: Lista de juegos con el nuevo juego incluido.
    """
    juegos_actualizados = juegos.copy()
    juegos_actualizados.append(nuevo_juego)
    return juegos_actualizados


def obtener_ventas_a_matriz(juegos: list, desarrolladora: str) -> list:
    """Construye la matriz de ventas de una desarrolladora.
    Cada fila: [precio, copias_vendidas, ingreso_total].

    Args:
        juegos (list): Lista de diccionarios de juegos.
        desarrolladora (str): Nombre de usuario de la desarrolladora.

    Returns:
        list: Matriz de ventas (lista de listas de 3 columnas).
    """
    matriz = []
    juegos_dev = filtrar_por_desarrolladora(juegos, desarrolladora)

    for i in range(len(juegos_dev)):
        precio = juegos_dev[i]["precio"]
        copias = juegos_dev[i]["copias_vendidas"]
        ingreso = precio * copias
        matriz.append([precio, copias, ingreso])

    return matriz



#LOGIN (Parte 1 + adaptado a Parte 2: usa lista dinámica)

def iniciar_sesion(usuarios: list) -> str:
    """Solicita usuario y contrasenia y verifica contra la lista cargada desde JSON.

    Args:
        usuarios (list): Lista de diccionarios de usuarios cargada desde usuarios.json.

    Returns:
        str: El rol del usuario que inicio sesion.
    """
    mostrar_encabezado("INICIO DE SESION")

    usuario = I.ingresar_usuario("Usuario: ")
    contrasenia = I.ingresar_contrasenia("Contrasenia: ")

    rol_encontrado = ""

    while rol_encontrado == "":
        for i in range(len(usuarios)):
            if usuarios[i]["usuario"] == usuario and usuarios[i]["contrasenia"] == contrasenia:
                rol_encontrado = usuarios[i]["rol"]
                break

        if rol_encontrado == "":
            print("\nError: Usuario o contraseña incorrectos. Intente nuevamente")
            usuario = I.ingresar_usuario("  Usuario: ")
            contrasenia = I.ingresar_contrasenia("  Contrasenia: ")

    print(f"\n  Bienvenido/a, {usuario}! Rol: {rol_encontrado.upper()}")
    return rol_encontrado, usuario



#OPCIONES DEL JUGADOR

def ver_perfil_jugador(usuarios: list, usuario_actual: str) -> None:
    """Muestra los datos del perfil del jugador logueado desde la lista dinámica.

    Args:
        usuarios (list): Lista de diccionarios de usuarios.
        usuario_actual (str): Nombre de usuario del jugador logueado.
    """
    mostrar_encabezado("PERFIL DEL JUGADOR")
    perfil = buscar_usuario(usuarios, usuario_actual)

    if perfil is None:
        print("  Error: No se encontro el perfil.")
        return

    print(f"Nombre        : {perfil.get('nombre', '-')}")
    print(f"Usuario       : {perfil['usuario']}")
    print(f"Pais          : {perfil.get('pais', '-')}")
    print(f"Rango         : {perfil.get('rango', '-')}")
    print(f"Nivel         : {perfil.get('nivel', '-')}")
    print(f"Horas jugadas : {perfil.get('horas_jugadas', '-')}")
    print(f"Logros        : {perfil.get('logros', '-')}")
    mostrar_separador()


def explorar_catalogo(juegos: list, compras: list, usuario_actual: str) -> tuple:
    """Permite al jugador buscar juegos por desarrolladora, elegir uno y comprarlo.
    Si la compra se confirma, actualiza y devuelve las listas de juegos y compras.

    Args:
        juegos (list): Lista de diccionarios de juegos.
        compras (list): Lista de diccionarios de compras.
        usuario_actual (str): Nombre de usuario del jugador logueado.

    Returns:
        tuple: (juegos actualizado, compras actualizado).
    """
    mostrar_encabezado("EXPLORAR CATALOGO")

    desarrolladora = I.ingresar_texto_minimo(
        "Ingrese el nombre de usuario de la desarrolladora: ",
        "Error: El nombre debe tener al menos 3 caracteres.",
        3
    )

    juegos_dev = filtrar_por_desarrolladora(juegos, desarrolladora)

    if len(juegos_dev) == 0:
        print(f"\n  No se encontraron juegos de '{desarrolladora}'.")
        return juegos, compras

    print(f"\n  Juegos de {desarrolladora}:")
    for i in range(len(juegos_dev)):
        print(f"  {i + 1}. {juegos_dev[i]['nombre']:<30} ${juegos_dev[i]['precio']}")

    opcion_juego = I.ingresar_opcion_menu(1, len(juegos_dev))
    juego_elegido = juegos_dev[opcion_juego - 1]

    #Verificar que el jugador no tenga el juego ya
    biblioteca = obtener_biblioteca_jugador(compras, usuario_actual)
    ya_tiene = False
    for i in range(len(biblioteca)):
        if biblioteca[i]["juego"] == juego_elegido["nombre"]:
            ya_tiene = True
            break

    if ya_tiene:
        print(f"\nYa tienes '{juego_elegido['nombre']}' en tu biblioteca.")
        return juegos, compras

    print(f"\nSeleccionaste: {juego_elegido['nombre']} - ${juego_elegido['precio']}")

    # Submenu metodos de pago
    print("\n  Metodos de pago:")
    for i in range(len(METODOS_PAGO)):
        print(f"  {i + 1}. {METODOS_PAGO[i]}")
    print("  0. Cancelar operacion")

    opcion_pago = I.ingresar_opcion_menu(0, len(METODOS_PAGO))

    if opcion_pago == 0:
        print("\n  Operacion cancelada.")
        return juegos, compras

    metodo_elegido = METODOS_PAGO[opcion_pago - 1]

    #Resumen y confirmacion
    print("\n  RESUMEN DE LA COMPRA")
    mostrar_separador()
    print(f"  Juego   : {juego_elegido['nombre']}")
    print(f"  Metodo  : {metodo_elegido}")
    print(f"  Total   : ${juego_elegido['precio']}")
    mostrar_separador()

    confirmado = I.ingresar_confirmacion("  Confirmar compra?")

    if not confirmado:
        print("\n  Compra cancelada.")
        return juegos, compras

    #Crear diccionario de compra
    nueva_compra = {
        "jugador": usuario_actual,
        "juego": juego_elegido["nombre"],
        "desarrolladora": juego_elegido["desarrolladora"],
        "precio": juego_elegido["precio"],
        "metodo_pago": metodo_elegido,
        "fecha": "2026-07-01"
    }
    compras.append(nueva_compra)

    for i in range(len(juegos)):
        if juegos[i]["nombre"] == juego_elegido["nombre"] and juegos[i]["desarrolladora"] == juego_elegido["desarrolladora"]:
            juegos[i]["copias_vendidas"] = juegos[i]["copias_vendidas"] + 1
            break

    #Persistir archivos
    guardar_json("juegos.json", juegos)
    guardar_json("compras.json", compras)

    print(f"\n  Compra realizada con exito! Disfruta '{juego_elegido['nombre']}'")
    return juegos, compras


def ver_biblioteca_jugador(compras: list, usuario_actual: str) -> None:
    """Muestra todos los juegos comprados por el jugador (biblioteca personal).

    Args:
        compras (list): Lista de diccionarios de compras.
        usuario_actual (str): Nombre de usuario del jugador logueado.
    """
    mostrar_encabezado("MI BIBLIOTECA")

    biblioteca = obtener_biblioteca_jugador(compras, usuario_actual)

    if len(biblioteca) == 0:
        print("  No tienes juegos en tu biblioteca todavia.")
        return

    print(f"  Total de juegos: {len(biblioteca)}\n")
    for i in range(len(biblioteca)):
        mostrar_compra(biblioteca[i])


def ver_logros_jugador() -> None:
    """Muestra los logros obtenidos por el jugador (hardcodeados). Sin cambios de Parte 1."""
    mostrar_encabezado("MIS LOGROS")

    cantidad = len(LOGROS_JUGADOR)
    print(f"  Logros obtenidos: {cantidad}\n")

    for i in range(cantidad):
        logro = LOGROS_JUGADOR[i]
        print(f"  {logro['nombre']}")
        print(f"  {logro['descripcion']}")
        print()


def cambiar_contrasenia_jugador(usuarios: list, usuario_actual: str) -> list:
    """Permite al jugador cambiar su contraseña. Persiste el cambio en usuarios.json.

    Args:
        usuarios (list): Lista de diccionarios de usuarios.
        usuario_actual (str): Nombre de usuario del jugador logueado.

    Returns:
        list: Lista de usuarios con la contraseña actualizada.
    """
    mostrar_encabezado("CAMBIAR CONTRASENIA")

    contrasenia_actual = I.ingresar_contrasenia("Ingrese su contraseña actual: ")

    indice_usuario = -1
    for i in range(len(usuarios)):
        if usuarios[i]["usuario"] == usuario_actual:
            indice_usuario = i
            break

    if indice_usuario == -1 or usuarios[indice_usuario]["contrasenia"] != contrasenia_actual:
        print("\n  Error: La contraseña actual es incorrecta.")
        return usuarios

    nueva = I.ingresar_contrasenia("Ingrese la nueva contraseña: ")
    confirmacion = I.ingresar_contrasenia("Confirme la nueva contraseña: ")

    if nueva != confirmacion:
        print("\n  Error: Las contraseñas no coinciden.")
        return usuarios

    usuarios[indice_usuario]["contrasenia"] = nueva
    guardar_json("usuarios.json", usuarios)
    print("\n  Contraseña actualizada correctamente.")
    return usuarios



#  OPCIONES DE LA DESARROLLADORA

def ver_datos_desarrolladora(usuarios: list, usuario_actual: str) -> None:
    """Muestra los datos del estudio desarrollador logueado desde la lista dinámica.

    Args:
        usuarios (list): Lista de diccionarios de usuarios.
        usuario_actual (str): Nombre de usuario de la desarrolladora logueada.
    """
    mostrar_encabezado("DATOS DEL ESTUDIO")
    perfil = buscar_usuario(usuarios, usuario_actual)

    if perfil is None:
        print("  Error: No se encontro el perfil.")
        return

    print(f"Nombre del estudio  : {perfil.get('nombre_estudio', '-')}")
    print(f"Pais                : {perfil.get('pais', '-')}")
    print(f"Genero principal    : {perfil.get('genero_principal', '-')}")
    print(f"Juegos publicados   : {perfil.get('juegos_publicados', '-')}")
    print(f"Empleados           : {perfil.get('empleados', '-')}")
    print(f"Año de fundacion    : {perfil.get('anio_fundacion', '-')}")
    mostrar_separador()


def publicar_juego_menu(juegos: list, usuario_actual: str) -> list:
    """Permite a la desarrolladora publicar un nuevo juego real en el catálogo.
    Verifica que el nombre no se repita para la misma desarrolladora.
    Pide confirmacion antes de agregar.

    Args:
        juegos (list): Lista de diccionarios de juegos.
        usuario_actual (str): Nombre de usuario de la desarrolladora logueada.

    Returns:
        list: Lista de juegos actualizada con el nuevo juego (o sin cambios si se cancela).
    """
    mostrar_encabezado("PUBLICAR JUEGO")

    nombre_juego = I.ingresar_texto_minimo(
        "  Nombre del videojuego: ",
        "  Error: El nombre debe tener al menos 3 caracteres.",
        3
    )

    #Verificar que no exista ya para esta desarrolladora
    juegos_dev = filtrar_por_desarrolladora(juegos, usuario_actual)
    nombre_repetido = False
    for i in range(len(juegos_dev)):
        if juegos_dev[i]["nombre"] == nombre_juego:
            nombre_repetido = True
            break

    if nombre_repetido:
        print(f"\n  Error: Ya tienes un juego llamado '{nombre_juego}' publicado.")
        return juegos

    precio = I.ingresar_precio("  Precio del juego ($): ")

    #Confirmacion
    print(f"\nJuego a publicar: {nombre_juego} - ${precio}")
    confirmado = I.ingresar_confirmacion("Confirmar publicacion?")

    if not confirmado:
        print("\nPublicacion cancelada.")
        return juegos

    nuevo_juego = {
        "nombre": nombre_juego,
        "desarrolladora": usuario_actual,
        "precio": precio,
        "copias_vendidas": 0
    }

    juegos_actualizados = publicar_juego(juegos, nuevo_juego)
    guardar_json("juegos.json", juegos_actualizados)

    print(f"\nEl juego '{nombre_juego}' fue publicado exitosamente!")
    return juegos_actualizados


def ver_ventas_desarrolladora(juegos: list, compras: list, usuario_actual: str) -> None:
    """Muestra la matriz de ventas real y el resumen calculado con funciones puras.

    Args:
        juegos (list): Lista de diccionarios de juegos.
        compras (list): Lista de diccionarios de compras.
        usuario_actual (str): Nombre de usuario de la desarrolladora logueada.
    """
    mostrar_encabezado("VENTAS DEL MES")

    juegos_dev = filtrar_por_desarrolladora(juegos, usuario_actual)

    if len(juegos_dev) == 0:
        print("  No tienes juegos publicados todavia.")
        return

    matriz = obtener_ventas_a_matriz(juegos, usuario_actual)
    mostrar_matriz_ventas(matriz, juegos_dev)

    resumen = calcular_ventas(compras, usuario_actual)
    print(f"Total copias vendidas : {resumen['total_copias']}")
    print(f"Ingreso total         : ${resumen['ingreso_total']:.2f}")
    mostrar_separador()


def ver_juegos_publicados(juegos: list, usuario_actual: str) -> None:
    """Muestra la lista de juegos publicados por la desarrolladora logueada.

    Args:
        juegos (list): Lista de diccionarios de juegos.
        usuario_actual (str): Nombre de usuario de la desarrolladora logueada.
    """
    mostrar_encabezado("MIS JUEGOS PUBLICADOS")

    juegos_dev = filtrar_por_desarrolladora(juegos, usuario_actual)

    if len(juegos_dev) == 0:
        print("  No tienes juegos publicados todavia.")
        return

    print(f"  {'#':<4} {'Titulo':<20} {'Precio':<12} {'Ventas'}")
    mostrar_separador()

    for i in range(len(juegos_dev)):
        juego = juegos_dev[i]
        print(f"  {i + 1:<4} {juego['nombre']:<20} ${juego['precio']:<11} {juego['copias_vendidas']} copias")

    mostrar_separador()


def actualizar_precio_juego(juegos: list, usuario_actual: str) -> list:
    """Permite a la desarrolladora actualizar el precio de uno de sus juegos.
    Persiste el cambio en juegos.json.

    Args:
        juegos (list): Lista de diccionarios de juegos.
        usuario_actual (str): Nombre de usuario de la desarrolladora logueada.

    Returns:
        list: Lista de juegos con el precio actualizado.
    """
    mostrar_encabezado("ACTUALIZAR PRECIO DE JUEGO")

    juegos_dev = filtrar_por_desarrolladora(juegos, usuario_actual)

    if len(juegos_dev) == 0:
        print("  No tienes juegos publicados todavia.")
        return juegos

    print("  Juegos disponibles:")
    for i in range(len(juegos_dev)):
        print(f"  {i + 1}. {juegos_dev[i]['nombre']:<20} ${juegos_dev[i]['precio']}")

    opcion = I.ingresar_opcion_menu(1, len(juegos_dev))
    juego_elegido = juegos_dev[opcion - 1]

    print(f"\n  Juego seleccionado: {juego_elegido['nombre']}")
    print(f"  Precio actual: ${juego_elegido['precio']}")

    nuevo_precio = I.ingresar_precio("  Nuevo precio ($): ")

    # Actualizar en la lista principal
    for i in range(len(juegos)):
        if juegos[i]["nombre"] == juego_elegido["nombre"] and juegos[i]["desarrolladora"] == usuario_actual:
            juegos[i]["precio"] = nuevo_precio
            break

    guardar_json("juegos.json", juegos)
    print(f"\n  Precio de '{juego_elegido['nombre']}' actualizado a ${nuevo_precio}")
    return juegos


#  OPCIONES DEL ADMINISTRADOR

def crear_usuario(usuarios: list) -> list:
    """Solicita y valida los datos para crear un nuevo usuario real.
    Verifica que el nombre de usuario no se repita.
    Pide confirmacion antes de agregar. Persiste en usuarios.json.

    Args:
        usuarios (list): Lista de diccionarios de usuarios.

    Returns:
        list: Lista de usuarios con el nuevo usuario agregado (o sin cambios si se cancela).
    """
    mostrar_encabezado("CREAR USUARIO")

    nuevo_usuario_nombre = I.ingresar_usuario("  Nombre de usuario: ")

    # Verificar que no exista ya
    while buscar_usuario(usuarios, nuevo_usuario_nombre) is not None:
        print(f"Error: El usuario '{nuevo_usuario_nombre}' ya existe. Ingrese otro.")
        nuevo_usuario_nombre = I.ingresar_usuario("  Nombre de usuario: ")

    nueva_contrasenia = I.ingresar_contrasenia("  Contrasenia: ")
    rol = I.ingresar_rol()

    nuevo_usuario = {
        "usuario": nuevo_usuario_nombre,
        "contrasenia": nueva_contrasenia,
        "rol": rol,
    }

    print(f"\n  Ingrese los datos del nuevo {rol}:")

    if rol == "jugador":
        nombre = I.ingresar_texto_minimo("Nombre completo: ", "  Error: minimo 3 caracteres.", 3)
        pais = I.ingresar_texto_minimo("Pais: ", "  Error: minimo 3 caracteres.", 3)
        nuevo_usuario["nombre"] = nombre
        nuevo_usuario["pais"] = pais
        nuevo_usuario["rango"] = "Bronce"
        nuevo_usuario["nivel"] = 1
        nuevo_usuario["horas_jugadas"] = 0
        nuevo_usuario["logros"] = 0
    else:
        nombre_estudio = I.ingresar_texto_minimo("  Nombre del estudio: ", "  Error: minimo 3 caracteres.", 3)
        pais = I.ingresar_texto_minimo("  Pais: ", "  Error: minimo 3 caracteres.", 3)
        nuevo_usuario["nombre_estudio"] = nombre_estudio
        nuevo_usuario["pais"] = pais
        nuevo_usuario["genero_principal"] = "-"
        nuevo_usuario["juegos_publicados"] = 0
        nuevo_usuario["empleados"] = 0
        nuevo_usuario["anio_fundacion"] = 2026

    # Mostrar todos los datos y pedir confirmacion
    print("\nDATOS DEL NUEVO USUARIO:")
    mostrar_separador()
    for clave in nuevo_usuario:
        if clave != "contrasenia":
            print(f"  {clave:<20}: {nuevo_usuario[clave]}")
    mostrar_separador()

    confirmado = I.ingresar_confirmacion("  Confirmar creacion del usuario?")

    if not confirmado:
        print("\n  Operacion cancelada.")
        return usuarios

    usuarios.append(nuevo_usuario)
    guardar_json("usuarios.json", usuarios)
    print(f"\n  Usuario '{nuevo_usuario_nombre}' creado exitosamente.")
    return usuarios


def borrar_usuario(usuarios: list, eliminados: list) -> tuple:
    """Muestra la lista de usuarios, pide cual borrar, pide confirmacion.
    Guarda al usuario en eliminados antes de borrarlo.
    Actualiza usuarios.json y eliminados.json.

    Args:
        usuarios (list): Lista de diccionarios de usuarios.
        eliminados (list): Lista de diccionarios de usuarios eliminados.

    Returns:
        tuple: (usuarios actualizado, eliminados actualizado).
    """
    mostrar_encabezado("BORRAR USUARIO")

    if len(usuarios) == 0:
        print("  No hay usuarios registrados.")
        return usuarios, eliminados

    print("  Usuarios registrados:")
    for i in range(len(usuarios)):
        mostrar_usuario_simple(i + 1, usuarios[i])

    nombre_a_borrar = I.ingresar_usuario("  Nombre de usuario a eliminar: ")

    #Buscar y repetir si no existe
    indice_a_borrar = -1
    while indice_a_borrar == -1:
        for i in range(len(usuarios)):
            if usuarios[i]["usuario"] == nombre_a_borrar:
                indice_a_borrar = i
                break
        if indice_a_borrar == -1:
            print(f"  Error: El usuario '{nombre_a_borrar}' no existe.")
            nombre_a_borrar = I.ingresar_usuario("  Nombre de usuario a eliminar: ")

    usuario_a_borrar = usuarios[indice_a_borrar]

    #Mostrar todos los datos y pedir confirmacion
    print("\nDATOS DEL USUARIO A ELIMINAR:")
    mostrar_separador()
    for clave in usuario_a_borrar:
        if clave != "contrasenia":
            print(f"  {clave:<20}: {usuario_a_borrar[clave]}")
    mostrar_separador()

    confirmado = I.ingresar_confirmacion("  Confirmar eliminacion?")

    if not confirmado:
        print("\n  Eliminacion cancelada.")
        return usuarios, eliminados

    usuario_eliminado = usuarios.pop(indice_a_borrar)
    eliminados.append(usuario_eliminado)

    guardar_json("usuarios.json", usuarios)
    guardar_json("eliminados.json", eliminados)

    print(f"\n  Usuario '{nombre_a_borrar}' eliminado correctamente.")
    return usuarios, eliminados


def ver_ranking_juegos(juegos: list) -> None:
    """Muestra el top 5 de juegos mas vendidos de la plataforma.
    Usa copia superficial para no modificar la lista original.

    Args:
        juegos (list): Lista de diccionarios de juegos.
    """
    mostrar_encabezado("RANKING DE JUEGOS MAS VENDIDOS")

    if len(juegos) == 0:
        print("  No hay juegos registrados en la plataforma.")
        return

    #Copia superficial (shallow copy) para no modificar la original
    juegos_ordenados = juegos.copy()

    #Bubble Sort por copias_vendidas de mayor a menor
    n = len(juegos_ordenados)
    for i in range(n - 1):
        for j in range(0, n - 1 - i):
            if juegos_ordenados[j]["copias_vendidas"] < juegos_ordenados[j + 1]["copias_vendidas"]:
                aux = juegos_ordenados[j]
                juegos_ordenados[j] = juegos_ordenados[j + 1]
                juegos_ordenados[j + 1] = aux

    cantidad_a_mostrar = 5
    if len(juegos_ordenados) < 5:
        cantidad_a_mostrar = len(juegos_ordenados)

    print(f"  Top {cantidad_a_mostrar} juegos:\n")
    for i in range(cantidad_a_mostrar):
        mostrar_juego_ranking(i + 1, juegos_ordenados[i])

    mostrar_separador()


def ver_informacion_sistema(usuarios: list) -> None:
    """Muestra submenu con informacion del sistema, integrantes y usuarios por rol.

    Args:
        usuarios (list): Lista de diccionarios de usuarios para filtrar por rol.
    """
    mostrar_encabezado("INFORMACION DEL SISTEMA")
    print("  1. Integrantes del grupo")
    print("  2. Descripcion del sistema")
    print("  3. Mostrar usuarios por rol")
    print("  4. Volver")

    opcion = I.ingresar_opcion_menu(1, 4)

    if opcion == 1:
        print("\n  Integrantes del grupo:")
        for i in range(len(INTEGRANTES)):
            print(f"    {i + 1}. {INTEGRANTES[i]}")

    elif opcion == 2:
        print("\n  ESTIM - TU PLATAFORMA DE VIDEOJUEGOS")
        print("  Es una plataforma de gestion de videojuegos online")
        print("  que permite a jugadores comprar juegos, a desarrolladoras")
        print("  publicar sus titulos y a administradores gestionar usuarios.")
        print("\n  Tipos de usuario:")
        print("  - Jugador       : Puede comprar juegos y ver su perfil.")
        print("  - Desarrolladora: Puede publicar juegos y ver ventas.")
        print("  - Administrador : Gestiona usuarios y el sistema.")

    elif opcion == 3:
        print("\n  Roles disponibles:")
        print("  1. Jugador")
        print("  2. Desarrolladora")
        print("  3. Administrador")
        opcion_rol = I.ingresar_opcion_menu(1, 3)

        roles = ["jugador", "desarrolladora", "administrador"]
        rol_elegido = roles[opcion_rol - 1]

        filtrados = filtrar_por_rol(usuarios, rol_elegido)

        mostrar_encabezado(f"USUARIOS CON ROL: {rol_elegido.upper()}")

        if len(filtrados) == 0:
            print(f"  No hay usuarios con rol {rol_elegido}.")
            return

        for i in range(len(filtrados)):
            print(f"\n  --- Usuario {i + 1} ---")
            for clave in filtrados[i]:
                if clave != "contrasenia":
                    print(f"  {clave:<20}: {filtrados[i][clave]}")


def suspender_usuario(usuarios: list) -> None:
    """Solicita el nombre de un usuario y simula su suspension.

    Args:
        usuarios (list): Lista de diccionarios de usuarios.
    """
    mostrar_encabezado("SUSPENDER USUARIO")

    usuario = I.ingresar_usuario("  Nombre de usuario a suspender: ")

    encontrado = buscar_usuario(usuarios, usuario)

    if encontrado is None:
        print(f"\nError: El usuario '{usuario}' no existe en el sistema.")
        return

    print(f"\n  Procesando suspension de '{usuario}'")
    print(f"  El usuario '{usuario}' fue suspendido correctamente.")
    print("  El usuario no podra iniciar sesion hasta ser reactivado.")