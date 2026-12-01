
from datetime import date
from decimal import Decimal

from PortFlow.models.enums import TransactionType
from PortFlow.models.transaction import Transaction


def add_transaction(transaction: Transaction, connection) -> int:

    cursor = connection.execute("""
        INSERT INTO transactions (asset_id, transaction_type, quantity, price, fee, date)
        VALUES (?,?,?,?,?,?) 
    """,
    (
        transaction.asset_id,
        transaction.transaction_type.value,
        str(transaction.quantity),
        str(transaction.price),
        str(transaction.fee),
        transaction.date.isoformat()
    )
)

    connection.commit()
    return cursor.lastrowid


def get_transaction_by_id(transaction_id: int, connection) -> Transaction | None:

    cursor = connection.execute("""
        SELECT id, transaction_type, quantity, price, fee, asset_id, date FROM transactions
        WHERE id = ?
    
    """, (transaction_id,))

    row = cursor.fetchone()
    if row is None:
        return None

    return Transaction(
            transaction_type = TransactionType(row["transaction_type"]),
            quantity = Decimal(row["quantity"]),
            price = Decimal(row["price"]),
            date=date.fromisoformat(row["date"]),
            fee = Decimal(row["fee"]),
            id = row["id"],
            asset_id= row["asset_id"]
    )


def get_all_transactions(connection) -> list[Transaction]:

    cursor = connection.execute("""
        SELECT id, transaction_type, quantity, price, fee, asset_id, date FROM transactions
    """)

    rows = cursor.fetchall()
    transactions = []

    for row in rows:
        transactions.append(Transaction(
            transaction_type = TransactionType(row["transaction_type"]),
            quantity = Decimal(row["quantity"]),
            price = Decimal(row["price"]),
            date=date.fromisoformat(row["date"]),
            fee = Decimal(row["fee"]),
            id = row["id"],
            asset_id= row["asset_id"]
            )
        )

    return transactions