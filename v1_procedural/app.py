#App Bancaria by Steve

balance = 1000.0
transactions = []  

def imprimir_menu():
    print()
    print("=== Menú Bancario ===")
    print("1) Depositar")
    print("2) Retirar")
    print("3) Ver saldo")
    print("4) Mostrar transacciones")
    print("5) Salir")
    print()

def validar_monto(texto):
    val = input(texto)
    if val.replace(".", "", 1).isdigit():
        monto = float(val)
        if monto <= 0:
            print("El monto debe ser mayor a 0.")
            return None
        return monto
    else:
        print("Entrada inválida. Debe ser un número.")
        return None

def depositar():
    global balance
    monto = validar_monto("Ingrese dinero a depositar: ")
    if monto is None:
        return
    balance += monto
    transactions.append(("DEPOSITO", monto, balance))
    print(f"Depósito realizado. Saldo: ${balance:.2f}")

def retirar():
    global balance
    monto = validar_monto("Ingrese el monto a retirar: ")
    if monto is None:
        return
    if monto > balance:
        print("Fondos insuficientes.")
        return
    balance -= monto
    transactions.append(("RETIRO", monto, balance))
    print(f"Retiro realizado. Saldo: ${balance:.2f}")

def mostrar_transacciones():
    if not transactions:
        print("No hay transacciones.")
        return
    print("\n--- Transacciones ---")
    for tipo, monto, bal in transactions:
        print(f"{tipo:8} | ${monto:.2f} | Saldo: ${bal:.2f}")

def main():
    while True:
        imprimir_menu()
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            depositar()
        elif opcion == "2":
            retirar()
        elif opcion == "3":
            print(f"Saldo actual: ${balance:.2f}")
        elif opcion == "4":
            mostrar_transacciones()
        elif opcion == "5":
            print("Saliendo...")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()