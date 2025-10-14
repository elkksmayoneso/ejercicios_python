""" programa que calcula el área de un cuadrado con el lado dado """

#funciones
def pedir_lado():
    print("digite la longitud del lado del cuadrado")
    lado = float(input())
    return lado

def calcular_area(lado):
    area = lado * lado
    return area

def mostrar_resultado(area):
    print(f"el área del cuadrado es: {area}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular área del cuadrado")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            lado = pedir_lado()
            area = calcular_area(lado)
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
