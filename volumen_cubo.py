""" programa que determina el volumen de un cubo con la longitud de un lado especificada """

#funciones
def pedir_lado():
    print("digite la longitud del lado del cubo")
    lado = float(input())
    return lado

def calcular_volumen(lado):
    volumen = lado ** 3
    return volumen

def mostrar_resultado(volumen):
    print(f"el volumen del cubo es: {volumen}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular volumen del cubo")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                lado = pedir_lado()
                volumen = calcular_volumen(lado)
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
