""" programa que calcula el residuo de la división entre dos números """

# funciones
def pedir_datos():
    print("Digite el dividendo:")
    num1 = int(input())
    print("Digite el divisor:")
    num2 = int(input())
    return num1, num2

def calcular_residuo(num1, num2):
    if num2 == 0:
        return "Error: no se puede dividir entre cero."
    else:
        residuo = num1 % num2
        return residuo

def mostrar_resultado(residuo):
    print(f"El residuo de la división es: {residuo}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular residuo de una división")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                num1, num2 = pedir_datos()
                residuo = calcular_residuo(num1, num2)
                mostrar_resultado(residuo)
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
