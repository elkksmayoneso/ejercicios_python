""" Programa que muestra el mayor de dos números """

# funciones
def pedir_datos():
    print("Digite el primer número")
    num1 = float(input())
    print("Digite el segundo número")
    num2 = float(input())
    return num1, num2

def calcular_mayor(num1, num2):
    mayor = (num1 + num2 + abs(num1 - num2)) / 2  # usando operadores aritméticos
    return mayor

def mostrar_resultado(mayor):
    print(f"El número mayor es: {mayor}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular el número mayor")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                num1, num2 = pedir_datos()
                mayor = calcular_mayor(num1, num2)
                mostrar_resultado(mayor)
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
