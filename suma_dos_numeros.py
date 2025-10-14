""" programa que calcula la suma de dos números """

#funciones
def pedir_datos():
    print("digite el primer número")
    num1 = float(input())
    print("digite el segundo número")
    num2 = float(input())
    return num1, num2

def calcular_suma(num1, num2):
    suma = num1 + num2
    return suma

def mostrar_resultado(suma):
    print(f"la suma de los dos números es: {suma}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular la suma de dos números")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                num1, num2 = pedir_datos()
                suma = calcular_suma(num1, num2)
                mostrar_resultado(suma)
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
