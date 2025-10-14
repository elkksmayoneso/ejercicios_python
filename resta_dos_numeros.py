""" programa que calcula la resta de dos números """

#funciones
def pedir_datos():
    print("digite el primer número")
    num1 = float(input())
    print("digite el segundo número")
    num2 = float(input())
    return num1, num2

def calcular_resta(num1, num2):
    resta = num1 - num2
    return resta

def mostrar_resultado(resta):
    print(f"la resta del primer número menos el segundo es: {resta}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular la resta de dos números")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                num1, num2 = pedir_datos()
                resta = calcular_resta(num1, num2)
                mostrar_resultado(resta)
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
