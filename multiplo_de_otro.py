""" Programa que determina si un número es múltiplo de otro """

# funciones
def pedir_datos():
    print("Digite el primer número")
    num1 = int(input())
    print("Digite el segundo número")
    num2 = int(input())
    return num1, num2

def es_multiplo(num1, num2):
    return num1 % num2 == 0

def mostrar_resultado(num1, num2, resultado):
    if resultado:
        print(f"{num1} es múltiplo de {num2}")
    else:
        print(f"{num1} no es múltiplo de {num2}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Verificar múltiplos")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                num1, num2 = pedir_datos()
                if num2 != 0:
                    resultado = es_multiplo(num1, num2)
                    mostrar_resultado(num1, num2, resultado)
                else:
                    print("Error: el segundo número no puede ser cero.")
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
