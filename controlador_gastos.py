def registrar_gasto(gastos):
    print("\n--- REGISTRAR GASTO ---")
    
    placa = input("Ingrese la placa del vehiculo: ").strip().upper()
    if not placa:
        print("La placa no puede estar vacía.")
        return
    
    concepto = input("Ingrese el concepto del gasto: ").strip()
    if not concepto:
        print("El concepto no puede estar vacío.")
        return

    try:
        valor = float(input("Ingrese el valor del gasto: "))
    except ValueError:
        print("Error: Debe ingresar un numero valido.")
        return

    if valor <= 0:
        print("El valor debe ser mayor a 0.")
        return
    

    gasto = {
        "placa": placa,
        "concepto": concepto,
        "valor": valor
    }

    gastos.append(gasto)

    print("Gasto registrado correctamente.")


def mostrar_total_gastos(gastos):
    total = sum(gasto["valor"] for gasto in gastos)
    print(f"\nTotal gastado: ${total:.2f}")


def buscar_gasto_por_placa(gastos):
    placa = input("Ingrese la placa del vehiculo: ").strip().upper()

    gastos_encontrados = []

    for gasto in gastos:
        if gasto["placa"] == placa:
            gastos_encontrados.append(gasto)

    if gastos_encontrados:
        print(f"\nGastos encontrados para la placa {placa}:")

        for gasto in gastos_encontrados:
            print(f"- {gasto['concepto']}: ${gasto['valor']:.2f}")

    else:
        print("No se encontraron gastos para esa placa.")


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
            print("Opcion no valida.")


if __name__ == "__main__":
    main()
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