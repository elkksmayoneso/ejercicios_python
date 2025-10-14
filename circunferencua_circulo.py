""" programa que calcula la circunferencia de un círculo """

#funciones
def pedir_radio():
    print("Digite el radio del círculo:")
    radio = float(input())
    return radio

def calcular_circunferencia(radio):
    circunferencia = 2 * 3.1416 * radio
    return circunferencia

def mostrar_resultado_circunferencia(circunferencia):
    print(f"La circunferencia del círculo es: {circunferencia}")

def menu_circulo():
    while True:
        print("\nMENÚ DE OPCIONES - CÍRCULO")
        print("1. Calcular circunferencia del círculo")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                radio = pedir_radio()
                circunferencia = calcular_circunferencia(radio)
                mostrar_resultado_circunferencia(circunferencia)
            case "2":
                print("Regresando al menú anterior...\n")
                break
            case "3":
                print("Saliendo del programa...")
                exit()
            case _:
                print("Opción no válida, intente de nuevo.")

#algoritmo principal
menu_circulo()
