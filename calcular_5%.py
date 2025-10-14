""" Programa que calcula el 5% de interés sobre una cantidad de dinero """

# funciones
def pedir_cantidad():
    print("Digite la cantidad de dinero en la cuenta")
    cantidad = float(input())
    return cantidad

def calcular_interes(cantidad):
    interes = cantidad * 0.05
    total = cantidad + interes
    return interes, total

def mostrar_resultado(interes, total):
    print(f"El interés ganado es: {interes}")
    print(f"El total en la cuenta después del interés es: {total}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular interés")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                cantidad = pedir_cantidad()
                interes, total = calcular_interes(cantidad)
                mostrar_resultado(interes, total)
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
