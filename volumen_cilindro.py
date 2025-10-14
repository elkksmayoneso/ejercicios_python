""" programa que determina el volumen de un cilindro con radio de la base y altura especificados """

#funciones
def pedir_datos():
    print("digite el radio del cilindro")
    radio = float(input())
    print("digite la altura del cilindro")
    altura = float(input())
    return radio, altura

def calcular_volumen(radio, altura):
    volumen = 3.1416 * (radio ** 2) * altura
    return volumen

def mostrar_resultado(volumen):
    print(f"el volumen del cilindro es: {volumen}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular volumen del cilindro")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            radio, altura = pedir_datos()
            volumen = calcular_volumen(radio, altura)
            mostrar_resultado(volumen)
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
