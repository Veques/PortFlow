import sqlite3
from PortFlow.models.enums import AssetType

from PortFlow.models.asset import Asset

def add_asset(asset: Asset,connection) -> int:
    
    cursor = connection.execute("""
        INSERT INTO assets (name, ticker, asset_type, currency)
        VALUES (?,?,?,?)
""", 
    (
        asset.name,
        asset.ticker,
        asset.asset_type.value,
        asset.currency
    )
)
    connection.commit()

    return cursor.lastrowid

def get_asset_by_id(id: int, connection) -> Asset | None:


    cursor = connection.execute("""
        SELECT name, ticker, asset_type, currency from assets
        WHERE id = ?     
    """, (id,))

    row = cursor.fetchone()
    if row is None:
        return None

    return Asset(
        id=id,
        name=row["name"],
        ticker=row["ticker"],
        asset_type=AssetType(row["asset_type"]),
        currency=row["currency"]
    )

def get_all_assets(connection) -> list[Asset]:

    cursor = connection.execute("""
        SELECT id, name, ticker, asset_type, currency from assets    
    """)

    rows = cursor.fetchall()
    assets = []
    for row in rows:
        assets.append(Asset(
            id=row["id"],
            name=row["name"],
            ticker=row["ticker"],
            asset_type=AssetType(row["asset_type"]),
            currency=row["currency"]
            )
        )
        
    return assets