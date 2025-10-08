#App bancaria OOP by Steve

from account import Account, load_all_accounts, save_all_accounts

def seleccionar_usuario(accounts):
    print("\nUsuarios disponibles:")
    for i, uname in enumerate(accounts.keys(), start=1):
        print(f"{i}) {uname}")
        print()
    print("n) Crear nuevo usuario")
    choice = input("Seleccione usuario o ingrese 'n' para crear nuevo usuario: ").strip()
    if choice.lower() == "n":
        return crear_usuario(accounts)
    if choice.isdigit():
        idx = int(choice) - 1
        if 0 <= idx < len(accounts):
            uname = list(accounts.keys())[idx]
            return accounts[uname]
    print("Selección inválida.")
    return None

def crear_usuario(accounts):
    uname = input("Ingrese nombre de usuario (sin espacios): ").strip()
    if not uname:
        print("Nombre inválido.")
        return None
    if uname in accounts:
        print("El usuario ya existe.")
        return accounts[uname]
    acc = Account(username=uname)
    accounts[uname] = acc
    save_all_accounts(accounts)
    print(f"Usuario '{uname}' creado con saldo inicial ${acc.balance:.2f}")
    return acc

def mostrar_menu(usuario: Account, accounts):
    while True:
        print(f"\n=== Menú Banco — Usuario: {usuario.username} ===")
        print("1) Depositar")
        print("2) Retirar")
        print("3) Ver saldo")
        print("4) Mostrar transacciones")
        print("5) Cambiar usuario")
        print("6) Salir")
        opt = input("Opción: ").strip()

        if opt == "1":
            val = input("Monto a depositar: ")
            try:
                monto = float(val)
                usuario.deposit(monto)
                save_all_accounts(accounts)
                print(f"Depósito exitoso. Saldo: ${usuario.balance:.2f}")
            except Exception as e:
                print(f"Error: {e}")

        elif opt == "2":
            val = input("Monto a retirar: ")
            try:
                monto = float(val)
                usuario.withdraw(monto)
                save_all_accounts(accounts)
                print(f"Retiro exitoso. Saldo: ${usuario.balance:.2f}")
            except Exception as e:
                print(f"Error: {e}")

        elif opt == "3":
            print(f"Saldo actual: ${usuario.balance:.2f}")

        elif opt == "4":
            if not usuario.transactions:
                print("No hay transacciones.")
            else:
                print("\n--- Transacciones ---")
                for t in usuario.transactions:
                    print(f"{t['type']:8} | ${t['amount']:.2f} | Saldo: ${t['balance_after']:.2f}")

        elif opt == "5":
            return  
        elif opt == "6":
            print("Saliendo...")
            exit(0)
        else:
            print("Opción inválida.")

def main():
    accounts = load_all_accounts()
    if not accounts:
        print("No hay usuarios. Cree uno nuevo.")
    while True:
        usuario = seleccionar_usuario(accounts)
        if usuario:
            mostrar_menu(usuario, accounts)

if __name__ == "__main__":
    main()