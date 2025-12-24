import logging
from transaction_manager import TransactionManager

logging.basicConfig(
    filename="app.log",          
    filemode="a",                
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def main():
    manager = TransactionManager("transactions.csv", initial_balance=1000)

    manager.generate_transactions(count=20)

    total, credit, debit, balance = manager.summary()

    print("\n---------------------------------------")
    print("        TRANSACTION SUMMARY")
    print("---------------------------------------")
    print(f"Total Transactions : {total}")
    print(f"Total Credit       : {credit}")
    print(f"Total Debit        : {debit}")
    print(f"Final Balance      : {balance}")
    print("---------------------------------------\n")


if __name__ == "__main__":
    main()
