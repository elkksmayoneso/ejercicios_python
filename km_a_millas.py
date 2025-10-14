""" programa que convierte kilómetros a millas """

#funciones
def pedir_kilometros():
    print("digite la cantidad de kilómetros")
    kilometros = float(input())
    return kilometros

def convertir_a_millas(kilometros):
    millas = kilometros * 0.621371
    return millas

def mostrar_resultado(millas):
    print(f"la distancia en millas es: {millas}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Convertir kilómetros a millas")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            kilometros = pedir_kilometros()
            millas = convertir_a_millas(kilometros)
            mostrar_resultado(millas)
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
