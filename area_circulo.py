""" programa que calcula el área de un círculo con su radio dado """

#funciones
def pedir_radio():
    print("digite el radio del círculo")
    radio = float(input())
    return radio

def calcular_area(radio):
    area = 3.1416 * (radio ** 2)
    return area

def mostrar_resultado(area):
    print(f"el área del círculo es: {area}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular área del círculo")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            radio = pedir_radio()
            area = calcular_area(radio)
            mostrar_resultado(area)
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
