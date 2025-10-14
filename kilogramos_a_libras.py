""" programa que convierte libras a kilogramos """

#funciones
def pedir_libras():
    print("digite el peso en libras")
    libras = float(input())
    return libras

def convertir_a_kilogramos(libras):
    kilogramos = libras * 0.453592
    return kilogramos

def mostrar_resultado(kilogramos):
    print(f"el equivalente en kilogramos es: {kilogramos}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Convertir libras a kilogramos")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                libras = pedir_libras()
                kilogramos = convertir_a_kilogramos(libras)
                mostrar_resultado(kilogramos)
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
