
import pytest
from datetime import date
from decimal import Decimal

from PortFlow.database.connection import get_connection
from PortFlow.database.schema import create_tables
from PortFlow.models.asset import Asset
from PortFlow.models.transaction import Transaction
from PortFlow.models.enums import AssetType, TransactionType
from PortFlow.repositories.asset_repository import add_asset
from PortFlow.repositories.transaction_repository import (
    add_transaction,
    get_transaction_by_id,
    get_all_transactions
)


@pytest.fixture
def connection():
    connection = get_connection()
    create_tables(connection)

    # Czyści tabelę
    connection.execute("DELETE FROM transactions")
    connection.execute("DELETE FROM assets")
    connection.commit()

    yield connection

    connection.close()


@pytest.fixture
def nvda_id(connection):
    nvda = Asset(
        name="Nvidia",
        ticker="NVDA",
        asset_type=AssetType.STOCK,
        currency="USD"
    )

    return add_asset(nvda, connection)


@pytest.fixture
def sample_transaction(nvda_id):
    return Transaction(
        asset_id=nvda_id,
        transaction_type=TransactionType.BUY,
        quantity=Decimal("2.5"),
        price=Decimal("180.50"),
        fee=Decimal("1.00"),
        date=date(2026, 12, 1)
    )


def test_add_transaction(connection, sample_transaction):
    transaction_id = add_transaction(sample_transaction, connection)

    assert isinstance(transaction_id, int)
    assert transaction_id > 0


def test_get_transaction_by_id(connection, sample_transaction):
    transaction_id = add_transaction(sample_transaction, connection)

    result = get_transaction_by_id(transaction_id, connection)

    assert result is not None
    assert result.id == transaction_id
    assert result.asset_id == sample_transaction.asset_id
    assert result.transaction_type == TransactionType.BUY
    assert result.quantity == Decimal("2.5")
    assert result.price == Decimal("180.50")
    assert result.fee == Decimal("1.00")
    assert result.date == date(2026, 12, 1)


def test_get_transaction_by_nonexistent_id(connection):
    result = get_transaction_by_id(9999, connection)

    assert result is None


def test_get_all_transactions(connection, nvda_id):
    first = Transaction(
        asset_id=nvda_id,
        transaction_type=TransactionType.BUY,
        quantity=Decimal("2.5"),
        price=Decimal("180.50"),
        fee=Decimal("1.00"),
        date=date(2026, 12, 1)
    )

    second = Transaction(
        asset_id=nvda_id,
        transaction_type=TransactionType.SELL,
        quantity=Decimal("1.0"),
        price=Decimal("200.00"),
        fee=Decimal("0.50"),
        date=date(2026, 12, 2)
    )

    add_transaction(first, connection)
    add_transaction(second, connection)

    results = get_all_transactions(connection)

    assert len(results) == 2
    assert all(isinstance(item, Transaction) for item in results)
    assert results[0].transaction_type == TransactionType.BUY
    assert results[1].transaction_type == TransactionType.SELL


def test_transaction_types_after_reading(connection, sample_transaction):
    transaction_id = add_transaction(sample_transaction, connection)

    result = get_transaction_by_id(transaction_id, connection)

    assert isinstance(result.quantity, Decimal)
    assert isinstance(result.price, Decimal)
    assert isinstance(result.fee, Decimal)
    assert isinstance(result.date, date)
    assert isinstance(result.transaction_type, TransactionType)
