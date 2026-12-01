from PortFlow.database.connection import get_connection
from PortFlow.database.schema import create_tables
from PortFlow.models import Asset, Transaction, AssetType, TransactionType
from PortFlow.repositories.asset_repository import add_asset, get_all_assets, get_asset_by_id


connection = get_connection()
create_tables(connection)

nvda = Asset("Nvidia", "NVDA", AssetType.STOCK, "USD")
aapl = Asset("Apple", "AAPL", AssetType.STOCK, "USD")

add_asset(nvda,connection)
add_asset(aapl,connection)

print(get_all_assets(connection))
print(get_asset_by_id(1, connection))


connection.close()