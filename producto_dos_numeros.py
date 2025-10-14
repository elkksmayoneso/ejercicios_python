""" programa que calcula el producto de dos números """

# funciones
def pedir_datos():
    print("Digite el primer número:")
    num1 = float(input())
    print("Digite el segundo número:")
    num2 = float(input())
    return num1, num2

def calcular_producto(num1, num2):
    producto = num1 * num2
    return producto

def mostrar_resultado(producto):
    print(f"El producto de los dos números es: {producto}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular producto de dos números")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                num1, num2 = pedir_datos()
                producto = calcular_producto(num1, num2)
                mostrar_resultado(producto)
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
