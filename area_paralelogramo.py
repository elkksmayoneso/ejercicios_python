""" programa que calcula el área de un paralelogramo con base y altura dadas """

#funciones
def pedir_datos():
    print("digite la base del paralelogramo")
    base = float(input())
    print("digite la altura del paralelogramo")
    altura = float(input())
    return base, altura

def calcular_area(base, altura):
    area = base * altura
    return area

def mostrar_resultado(area):
    print(f"el área del paralelogramo es: {area}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular área del paralelogramo")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                base, altura = pedir_datos()
                area = calcular_area(base, altura)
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
