def registrar_gasto(gastos):
    pass


def mostrar_total_gastos(gastos):
    pass


def buscar_gasto_por_placa(gastos):
    pass


def mostrar_menu():
    print("\n========================================")
    print("   SISTEMA DE GESTION - TRANSPORTES S.A.")
    print("========================================")
    print("1. Registrar Gasto")
    print("2. Ver Total Gastado")
    print("3. Buscar por Placa")
    print("4. Salir")
    print("========================================")


def main():
    gastos = [] 
    
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            registrar_gasto(gastos)
        elif opcion == "2":
            mostrar_total_gastos(gastos)
        elif opcion == "3":
            buscar_gasto_por_placa(gastos)
        elif opcion == "4":
            print("Cerrando el sistema... ¡Buen viaje!")
            break
        else:
            print("Opcion no valida, por favor elija entre 1 y 4.")


if __name__ == "__main__":
    main()