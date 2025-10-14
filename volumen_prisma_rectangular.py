""" programa que determina el volumen de un prisma rectangular con longitud, ancho y altura especificados """

#funciones
def pedir_datos():
    print("digite la longitud del prisma")
    longitud = float(input())
    print("digite el ancho del prisma")
    ancho = float(input())
    print("digite la altura del prisma")
    altura = float(input())
    return longitud, ancho, altura

def calcular_volumen(longitud, ancho, altura):
    volumen = longitud * ancho * altura
    return volumen

def mostrar_resultado(volumen):
    print(f"el volumen del prisma rectangular es: {volumen}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular volumen del prisma rectangular")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            longitud, ancho, altura = pedir_datos()
            volumen = calcular_volumen(longitud, ancho, altura)
            mostrar_resultado(volumen)
        elif opcion == "2":
            print("Regresando al menú anterior...\n")
            break
        elif opcion == "3":
            print("Saliendo del programa...")
            exit()
        else:
            print("Opción no válida, intente de nuevo.")

#algoritmo principal
menu()
