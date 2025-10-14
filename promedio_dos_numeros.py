""" Programa que calcula el promedio de dos números """

# funciones
def pedir_datos():
    print("Digite el primer número")
    num1 = float(input())
    print("Digite el segundo número")
    num2 = float(input())
    return num1, num2

def calcular_promedio(num1, num2):
    promedio = (num1 + num2) / 2
    return promedio

def mostrar_resultado(promedio):
    print(f"El promedio de los dos números es: {promedio}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular promedio")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                num1, num2 = pedir_datos()
                promedio = calcular_promedio(num1, num2)
                mostrar_resultado(promedio)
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
