#Gestión de cuentas 

import json
from pathlib import Path
from typing import Dict, List

DATA_FILE = Path(__file__).parent / "accounts.json"

class Account:
    def __init__(self, username: str, balance: float = 1000.0, transactions: List[Dict] = None):
        self.username = username
        self.balance = float(balance)
        self.transactions = transactions or []

    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("El depósito debe ser mayor a 0.")
        self.balance += amount
        self._add_transaction("DEPOSITO", amount)
        return self.balance

    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("El retiro debe ser mayor a 0.")
        if amount > self.balance:
            raise ValueError("Fondos insuficientes.")
        self.balance -= amount
        self._add_transaction("RETIRO", amount)
        return self.balance

    def _add_transaction(self, tipo: str, amount: float):
        entry = {
            "type": tipo,
            "amount": float(amount),
            "balance_after": float(self.balance)
        }
        self.transactions.append(entry)

    def to_dict(self):
        return {
            "username": self.username,
            "balance": float(self.balance),
            "transactions": self.transactions
        }

def load_all_accounts() -> Dict[str, Account]:
    if not DATA_FILE.exists():
        return {}
    with DATA_FILE.open("r", encoding="utf-8") as f:
        raw = json.load(f)
        accounts = {}
        for uname, data in raw.items():
            accounts[uname] = Account(
                username=uname,
                balance=data.get("balance", 1000.0),
                transactions=data.get("transactions", [])
            )
        return accounts

def save_all_accounts(accounts: Dict[str, Account]):
    serializable = {uname: acc.to_dict() for uname, acc in accounts.items()}
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(serializable, f, indent=2, ensure_ascii=False)