
# =========================================================
# PROYECTO INTEGRADOR
# GENERADOR DE CONTRASEÑAS SEGURAS
# Asignatura: Lógica de Programación
# =========================================================

import random
import string


# ---------------------------------------------------------
# FUNCIÓN PARA VALIDAR LA LONGITUD
# ---------------------------------------------------------

def validar_longitud():

    while True:

        try:
            longitud = int(input("\nIngrese la longitud (8 a 32): "))

            if 8 <= longitud <= 32:
                return longitud
            else:
                print("La longitud debe estar entre 8 y 32 caracteres.")

        except ValueError:
            print("Error: debe ingresar un número válido.")


# ---------------------------------------------------------
# FUNCIÓN PARA SELECCIONAR LOS TIPOS DE CARACTERES
# ---------------------------------------------------------

def seleccionar_caracteres():

    mayusculas = string.ascii_uppercase
    minusculas = string.ascii_lowercase
    numeros = string.digits
    simbolos = "!@#$%^&*"

    caracteres = ""
    categorias_seleccionadas = []

    print("\n========== SELECCIÓN DE CARACTERES ==========")

    opcion = input("¿Desea incluir mayúsculas? (si/no): ").lower()

    if opcion == "si":
        caracteres += mayusculas
        categorias_seleccionadas.append(mayusculas)

    opcion = input("¿Desea incluir minúsculas? (si/no): ").lower()

    if opcion == "si":
        caracteres += minusculas
        categorias_seleccionadas.append(minusculas)

    opcion = input("¿Desea incluir números? (si/no): ").lower()

    if opcion == "si":
        caracteres += numeros
        categorias_seleccionadas.append(numeros)

    opcion = input("¿Desea incluir símbolos? (si/no): ").lower()

    if opcion == "si":
        caracteres += simbolos
        categorias_seleccionadas.append(simbolos)

    if len(categorias_seleccionadas) < 2:
        print("\nDebe seleccionar al menos dos categorías.")
        return "", []

    return caracteres, categorias_seleccionadas


# ---------------------------------------------------------
# FUNCIÓN PARA GENERAR UNA CONTRASEÑA
# ---------------------------------------------------------

def generar_contrasena(longitud, caracteres, categorias):

    contrasena = ""

    # Incluir al menos un carácter de cada categoría elegida
    for categoria in categorias:
        contrasena += random.choice(categoria)

    # Completar la longitud solicitada
    while len(contrasena) < longitud:
        caracter = random.choice(caracteres)
        contrasena += caracter

    # Mezclar los caracteres para obtener una contraseña aleatoria
    contrasena = list(contrasena)
    random.shuffle(contrasena)

    contrasena = "".join(contrasena)

    return contrasena


# ---------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------

def programa_principal():

    print("==============================================")
    print("       GENERADOR DE CONTRASEÑAS SEGURAS")
    print("==============================================")

    continuar = True

    while continuar:

        longitud = validar_longitud()

        caracteres, categorias = seleccionar_caracteres()

        if caracteres != "":

            contrasena = generar_contrasena(
                longitud, caracteres, categorias
            )

            print("\n========== CONTRASEÑA GENERADA ==========")
            print("Su contraseña segura es:", contrasena)

            otra = input(
                "\n¿Desea generar otra contraseña? (si/no): "
            ).lower().strip()

            if otra == "si":
                print("\nVamos a generar otra contraseña.")

            elif otra == "no":
                continuar = False
                print("\nGracias por utilizar el programa.")
                print("Programa finalizado.")

            else:
                print("\nRespuesta no válida. Intente nuevamente.")
        
        else:
            print("\nIntente seleccionar nuevamente los caracteres.")


# ---------------------------------------------------------
# INICIAR EL PROGRAMA
# ---------------------------------------------------------

programa_principal()
