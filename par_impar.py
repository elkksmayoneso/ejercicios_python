""" programa que determina si un número es par o impar """

#funciones
def pedir_numero():
    print("Digite un número entero:")
    numero = int(input())
    return numero

def determinar_paridad(numero):
    if numero % 2 == 0:
        return "par"
    else:
        return "impar"

def mostrar_resultado_paridad(resultado, numero):
    print(f"El número {numero} es {resultado}.")

def menu_paridad():
    while True:
        print("\nMENÚ DE OPCIONES - PAR O IMPAR")
        print("1. Verificar si un número es par o impar")
        print("2. Volver al menú anterior")
        print("3. Salir del programa")
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                numero = pedir_numero()
                resultado = determinar_paridad(numero)
                mostrar_resultado_paridad(resultado, numero)
            case "2":
                print("Regresando al menú anterior...\n")
                break
            case "3":
                print("Saliendo del programa...")
                exit()
            case _:
                print("Opción no válida, intente de nuevo.")

#algoritmo principal
menu_paridad()
