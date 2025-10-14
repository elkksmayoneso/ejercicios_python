""" programa que calcula la raíz cuadrada de un número """

import math

# funciones
def pedir_numero():
    print("Digite un número para calcular su raíz cuadrada:")
    numero = float(input())
    return numero

def calcular_raiz(numero):
    if numero < 0:
        return "Error: no se puede calcular la raíz de un número negativo."
    else:
        raiz = numero ** 0.5  # también se podría usar math.sqrt(numero)
        return raiz

def mostrar_resultado(raiz):
    print(f"La raíz cuadrada del número es: {raiz}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular raíz cuadrada de un número")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                numero = pedir_numero()
                raiz = calcular_raiz(numero)
                mostrar_resultado(raiz)
            case "2":
                print("Regresando al menú anterior...\n")
                break
            case "3":
                print("Saliendo del programa...")
                exit()
            case _:
                print("Opción no válida, intente de nuevo.")

# algoritmo principal
menu()
