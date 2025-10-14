""" programa que calcula el volumen de un prisma triangular """

#funciones
def pedir_datos():
    print("digite la longitud de la base del triángulo")
    base = float(input())
    print("digite la altura del triángulo")
    altura = float(input())
    print("digite el ancho del prisma")
    ancho = float(input())
    return base, altura, ancho

def calcular_volumen(base, altura, ancho):
    volumen = (base * altura / 2) * ancho
    return volumen

def mostrar_resultado(volumen):
    print(f"el volumen del prisma triangular es: {volumen}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular volumen del prisma triangular")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                base, altura, ancho = pedir_datos()
                volumen = calcular_volumen(base, altura, ancho)
                mostrar_resultado(volumen)
            case "2":
                print("Regresando al menú anterior...\n")
                break
            case "3":
                print("Saliendo del programa...")
                exit()
            case _:
                print("Opción no válida, intente de nuevo.")

#algoritmo principal
menu()
