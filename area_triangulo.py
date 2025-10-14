""" programa que calcula el área de un triángulo con base y altura dadas """

# funciones

def pedir_datos():
    print("Digite la base del triángulo:")
    base = float(input())
    print("Digite la altura del triángulo:")
    altura = float(input())
    return base, altura

def calcular_area(base, altura):
    area = (base * altura) / 2
    return area

def mostrar_resultado(area):
    print(f"El área del triángulo es: {area}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular área de un triángulo")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            base, altura = pedir_datos()
            area = calcular_area(base, altura)
            mostrar_resultado(area)
        elif opcion == "2":
            print("Regresando al menú anterior...\n")
            break
        elif opcion == "3":
            print("Saliendo del programa...")
            exit()
        else:
            print("Opción no válida, intente de nuevo.")

# algoritmo principal
menu()
