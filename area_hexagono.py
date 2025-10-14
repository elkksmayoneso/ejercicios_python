""" programa que calcula el área de un hexágono regular """

#funciones
def pedir_datos():
    print("digite el valor del lado del hexágono")
    lado = float(input())
    return lado

def calcular_area(lado):
    area = (3 * (3 ** 0.5) * (lado ** 2)) / 2
    return area

def mostrar_resultado(area):
    print(f"el área del hexágono es: {area}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular área del hexágono")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                lado = pedir_datos()
                area = calcular_area(lado)
                mostrar_resultado(area)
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
