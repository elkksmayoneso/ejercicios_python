""" Programa que calcula el 10% de descuento de un artículo """

# funciones
def pedir_precio():
    print("Digite el precio del artículo")
    precio = float(input())
    return precio

def calcular_descuento(precio):
    descuento = precio * 0.10
    precio_final = precio - descuento
    return descuento, precio_final

def mostrar_resultado(descuento, precio_final):
    print(f"El descuento es: {descuento}")
    print(f"El precio final con descuento es: {precio_final}")

def menu():
    while True:
        print("\nMENÚ DE OPCIONES")
        print("1. Calcular descuento del artículo")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                precio = pedir_precio()
                descuento, precio_final = calcular_descuento(precio)
                mostrar_resultado(descuento, precio_final)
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
