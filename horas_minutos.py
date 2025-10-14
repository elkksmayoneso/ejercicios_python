""" programa que convierte horas a minutos """

#funciones
def pedir_horas():
    print("Digite la cantidad de horas:")
    horas = float(input())
    return horas

def convertir_a_minutos(horas):
    minutos = horas * 60
    return minutos

def mostrar_resultado_minutos(minutos):
    print(f"El equivalente en minutos es: {minutos}")

def menu_conversion():
    while True:
        print("\nMENÚ DE OPCIONES - CONVERSIÓN DE HORAS")
        print("1. Convertir horas a minutos")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                horas = pedir_horas()
                minutos = convertir_a_minutos(horas)
                mostrar_resultado_minutos(minutos)
            case "2":
                print("Regresando al menú anterior...\n")
                break
            case "3":
                print("Saliendo del programa...")
                exit()
            case _:
                print("Opción no válida, intente de nuevo.")

#algoritmo principal
menu_conversion()
