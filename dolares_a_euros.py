""" programa que convierte dólares a euros utilizando una tasa de cambio dada """

#funciones
def pedir_datos():
    print("digite la cantidad en dólares")
    dolares = float(input())
    print("digite la tasa de cambio (1 dólar = ? euros)")
    tasa = float(input())
    return dolares, tasa

def convertir_a_euros(dolares, tasa):
    euros = dolares * tasa
    return euros

def mostrar_resultado(euros):
    print(f"la cantidad en euros es: {euros}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Convertir dólares a euros")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            dolares, tasa = pedir_datos()
            euros = convertir_a_euros(dolares, tasa)
            mostrar_resultado(euros)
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
