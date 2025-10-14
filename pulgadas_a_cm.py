""" programa que convierte pulgadas a centímetros """

#funciones
def pedir_pulgadas():
    print("digite la cantidad de pulgadas")
    pulgadas = float(input())
    return pulgadas

def convertir_a_centimetros(pulgadas):
    centimetros = pulgadas * 2.54
    return centimetros

def mostrar_resultado(centimetros):
    print(f"la cantidad en centímetros es: {centimetros}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Convertir pulgadas a centímetros")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            pulgadas = pedir_pulgadas()
            centimetros = convertir_a_centimetros(pulgadas)
            mostrar_resultado(centimetros)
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
