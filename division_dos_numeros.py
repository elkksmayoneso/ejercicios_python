""" programa que calcula la división de dos números """

# funciones
def pedir_datos():
    print("Digite el dividendo:")
    num1 = float(input())
    print("Digite el divisor:")
    num2 = float(input())
    return num1, num2

def calcular_division(num1, num2):
    if num2 == 0:
        return "Error: no se puede dividir entre cero."
    else:
        division = num1 / num2
        return division

def mostrar_resultado(resultado):
    print(f"El resultado de la división es: {resultado}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular división de dos números")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                num1, num2 = pedir_datos()
                resultado = calcular_division(num1, num2)
                mostrar_resultado(resultado)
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
