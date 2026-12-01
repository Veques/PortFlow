from datetime import date
from decimal import Decimal

from PortFlow.database.connection import get_connection
from PortFlow.database.schema import create_tables
from PortFlow.models import Asset, Transaction, AssetType, TransactionType
from PortFlow.repositories.asset_repository import add_asset, get_all_assets, get_asset_by_id
from PortFlow.repositories.transaction_repository import add_transaction, get_all_transactions, get_transaction_by_id


connection = get_connection()
create_tables(connection)

nvda = Asset("Nvidia", "NVDA", AssetType.STOCK, "USD")
aapl = Asset("Apple", "AAPL", AssetType.STOCK, "USD")

nvda_id = add_asset(nvda,connection)
add_asset(aapl,connection)

#print(get_all_assets(connection))
#print(get_asset_by_id(1, connection))

transaction = Transaction(
    asset_id=nvda_id,
    transaction_type=TransactionType.BUY,
    quantity=Decimal("2.5"),
    price=Decimal("180.50"),
    fee=Decimal("1.00"),
    date=date(2026, 12, 1)
)

transaction_id = add_transaction(transaction, connection)
print(transaction_id)
print(get_transaction_by_id(transaction_id, connection))

print(get_all_transactions(connection))

connection.close()