# Importamos las herramientas necesarias para generar contrasenas
import random
import string
# Funcion que genera una contrasena aleatoria
def generar_contrasena(longitud, caracteres):
    contrasena = ""
    # Repetimos el proceso hasta completar la longitud solicitada
    for i in range(longitud):
        caracter = random.choice(caracteres)
        contrasena += caracter

    return contrasena 
print("GENERADOR DE CONTRASEÑAS SEGURAS")
# Solicitamos al usuario la longitud de la contrasena
longitud = int(input("Ingrese la longitud de la contraseña (8 a 32): "))
# Verificamos que la longitud este entre 8 y 32 caracteres
while longitud < 8 or longitud > 32:
    print("La longitud debe estar entre 8 y 32.")
    longitud = int(input("Ingrese nuevamente la longitud: "))
# Solicitamos los tipos de caracteres que desea incluir
caracteres = ""

while True:
    print("Seleccione los tipos de caracteres:")

    incluir_mayusculas = input("Desea incluir mayusculas? (si/no): ")
    incluir_minusculas = input("Desea incluir minusculas? (si/no): ")
    incluir_numeros = input("Desea incluir numeros? (si/no): ")
    incluir_simbolos = input("Desea incluir simbolos? (si/no): ")

    caracteres = ""
    # Agregamos los caracteres seleccionados por el usuario
    if incluir_mayusculas == "si":
        caracteres += string.ascii_uppercase

    if incluir_minusculas == "si":
        caracteres += string.ascii_lowercase

    if incluir_numeros == "si":
        caracteres += string.digits

    if incluir_simbolos == "si":
        caracteres += "!@#$%&*_"
    # Comprobamos que el usuario seleccione al menos un tipo de caracter
    while caracteres == "":
        print("Debe seleccionar al menos un tipo de caracter.")
        incluir_mayusculas = input("Incluir mayusculas? (si/no): ")
        incluir_minusculas = input("Incluir minusculas? (si/no): ")
        incluir_numeros = input("Incluir numeros? (si/no): ")
        incluir_simbolos = input("Incluir simbolos? (si/no): ")

        if incluir_mayusculas == "si":
            caracteres += string.ascii_uppercase

        if incluir_minusculas == "si":
            caracteres += string.ascii_lowercase

        if incluir_numeros == "si":
            caracteres += string.digits

        if incluir_simbolos == "si":
            caracteres += "!@#$%&*_"
    # Generamos la contrasena con los caracteres seleccionados
    contrasena = generar_contrasena(longitud, caracteres)
    # Mostramos la contrasena generada
    print("Su contrasena generada es:", contrasena)
    # Preguntamos si el usuario desea generar otra contrasena
    otra = input("Desea generar otra contrasena? (si/no): ")

    if otra != "si":
        print("Gracias por utilizar el generador.")
        break
