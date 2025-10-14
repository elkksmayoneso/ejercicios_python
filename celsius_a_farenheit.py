""" programa que convierte grados Celsius a grados Fahrenheit """

#funciones
def pedir_grados():
    print("digite los grados Celsius")
    celsius = float(input())
    return celsius

def convertir_a_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

def mostrar_resultado(fahrenheit):
    print(f"los grados Fahrenheit son: {fahrenheit}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Convertir Celsius a Fahrenheit")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            celsius = pedir_grados()
            fahrenheit = convertir_a_fahrenheit(celsius)
            mostrar_resultado(fahrenheit)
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
