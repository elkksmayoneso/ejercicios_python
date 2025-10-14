""" programa que determina el volumen de una esfera con su radio dado """

# funciones

def pedir_radio():
    print("Digite el radio de la esfera:")
    radio = float(input())
    return radio

def calcular_volumen(radio):
    volumen = (4/3) * 3.1416 * (radio ** 3)
    return volumen

def mostrar_resultado(volumen):
    print(f"El volumen de la esfera es: {volumen}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular volumen de una esfera")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            radio = pedir_radio()
            volumen = calcular_volumen(radio)
            mostrar_resultado(volumen)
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
