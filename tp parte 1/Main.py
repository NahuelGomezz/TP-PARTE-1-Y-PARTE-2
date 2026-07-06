from Prints import mostrar_presentacion
from Funciones import iniciar_sesion
from Menu import ejecutar_menu_por_rol

mostrar_presentacion()


rol = iniciar_sesion()


ejecutar_menu_por_rol(rol)