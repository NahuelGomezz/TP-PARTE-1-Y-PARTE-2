from Prints import mostrar_presentacion
from Funciones import iniciar_sesion
from Menu import ejecutar_menu_por_rol
from Archivos import cargar_json


usuarios  = cargar_json("usuarios.json")
juegos    = cargar_json("juegos.json")
compras   = cargar_json("compras.json")
eliminados = cargar_json("eliminados.json")


mostrar_presentacion()

#Login
rol, usuario_actual = iniciar_sesion(usuarios)

#Menu segun rol, pasando todas las listas dinámicas
usuarios, juegos, compras, eliminados = ejecutar_menu_por_rol(
    rol, usuarios, juegos, compras, eliminados, usuario_actual
)