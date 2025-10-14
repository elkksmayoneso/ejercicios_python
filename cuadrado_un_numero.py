""" programa que calcula el cuadrado de un número """

# funciones
def pedir_numero():
    print("Digite un número para calcular su cuadrado:")
    numero = float(input())
    return numero

def calcular_cuadrado(numero):
    cuadrado = numero * numero
    return cuadrado

def mostrar_resultado(cuadrado):
    print(f"El cuadrado del número es: {cuadrado}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular cuadrado de un número")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                numero = pedir_numero()
                cuadrado = calcular_cuadrado(numero)
                mostrar_resultado(cuadrado)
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
