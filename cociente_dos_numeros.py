""" Programa que muestra el cociente de la división entera de dos números """

# funciones
def pedir_datos():
    print("Digite el primer número (dividendo)")
    num1 = int(input())
    print("Digite el segundo número (divisor)")
    num2 = int(input())
    return num1, num2

def calcular_cociente(num1, num2):
    cociente = num1 // num2
    return cociente

def mostrar_resultado(cociente):
    print(f"El cociente de la división entera es: {cociente}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular cociente")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                num1, num2 = pedir_datos()
                if num2 != 0:
                    cociente = calcular_cociente(num1, num2)
                    mostrar_resultado(cociente)
                else:
                    print("Error: no se puede dividir entre cero.")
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
