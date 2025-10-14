""" programa que calcula el área de un rectángulo con longitud y ancho dados """

#funciones
def pedir_datos():
    print("digite la longitud del rectángulo")
    longitud = float(input())
    print("digite el ancho del rectángulo")
    ancho = float(input())
    return longitud, ancho

def calcular_area(longitud, ancho):
    area = longitud * ancho
    return area

def mostrar_resultado(area):
    print(f"el área del rectángulo es: {area}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular área del rectángulo")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            longitud, ancho = pedir_datos()
            area = calcular_area(longitud, ancho)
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
