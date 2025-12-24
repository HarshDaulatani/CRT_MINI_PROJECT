import random
import logging
from file import FileHandler

class TransactionManager:
    def __init__(self, filename, initial_balance=1000):
        self.filename = filename
        self.balance = initial_balance
        self.transaction_id = 1

    def generate_transactions(self, count=10):
        with FileHandler(self.filename, "w") as file:
            file.write("\nid,type,amount,balance\n")

            for _ in range(count):
                txn_type = random.choice(["CREDIT", "DEBIT"])
                if txn_type == "CREDIT":
                    amount = random.randint(100, 1000)
                    self.balance += amount
                else: 
                    if self.balance == 0:
                        continue
                    amount = random.randint(1, self.balance)
                    self.balance -= amount

                record = f"{self.transaction_id},{txn_type},{amount},{self.balance}\n"
                file.write(record)
                self.transaction_id += 1

    def read_transactions(self):
        with FileHandler(self.filename, "r") as file:
            next(file)

            for line in file:
                try:
                    txn_id, txn_type, amount, balance = line.strip().split(",")
                    yield {
                        "id": int(txn_id),
                        "type": txn_type,
                        "amount": int(amount),
                        "balance": int(balance)
                    }
                except Exception as e:
                    logging.error(f"Invalid record: {line.strip()}")

    def summary(self):
        total_txns = 0
        total_credit = 0
        total_debit = 0
        final_balance = 0

        for txn in self.read_transactions():
            total_txns += 1

            if txn["type"] == "CREDIT":
                total_credit += txn["amount"]
            else:
                total_debit += txn["amount"]

            final_balance = txn["balance"]

        return total_txns, total_credit, total_debit, final_balance
