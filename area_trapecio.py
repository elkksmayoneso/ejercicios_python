""" programa que calcula el área de un trapecio con sus longitudes de bases y altura especificadas """

#funciones
def pedir_datos():
    print("digite la base mayor del trapecio")
    base_mayor = float(input())
    print("digite la base menor del trapecio")
    base_menor = float(input())
    print("digite la altura del trapecio")
    altura = float(input())
    return base_mayor, base_menor, altura

def calcular_area(base_mayor, base_menor, altura):
    area = ((base_mayor + base_menor) * altura) / 2
    return area

def mostrar_resultado(area):
    print(f"el área del trapecio es: {area}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular área del trapecio")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            base_mayor, base_menor, altura = pedir_datos()
            area = calcular_area(base_mayor, base_menor, altura)
            mostrar_resultado(area)
        elif opcion == "2":
            print("Regresando al menú anterior...\n")
            break
        elif opcion == "3":
            print("Saliendo del programa...")
            exit()
        else:
            print("Opción no válida, intente de nuevo.")

#algoritmo principal
menu()
