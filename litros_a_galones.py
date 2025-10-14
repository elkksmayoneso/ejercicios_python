""" programa que convierte litros a galones """

#funciones
def pedir_datos():
    print("digite la cantidad de litros")
    litros = float(input())
    return litros

def convertir_a_galones(litros):
    galones = litros / 3.785
    return galones

def mostrar_resultado(galones):
    print(f"la cantidad equivalente en galones es: {galones}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Convertir litros a galones")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                litros = pedir_datos()
                galones = convertir_a_galones(litros)
                mostrar_resultado(galones)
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
