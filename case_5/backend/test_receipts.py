from datetime import date

import pytest
import receipts
from receipts import Item, Receipt, find_food, save, total_spent


@pytest.fixture(autouse=True)
def two_receipts(tmp_path, monkeypatch):
    monkeypatch.setattr(receipts, "DATABASE", tmp_path / "test.db")  # ? an empty database for each test
    save(Receipt(shop="Burger Bang", day=date(2026, 6, 20), total=57000, items=[Item(name="Hamburger", price=45000)]))
    save(Receipt(shop="Warung Sari", day=date(2026, 6, 25), total=30000, items=[Item(name="Nasi Goreng", price=30000)]))


def test_what_did_i_buy():
    assert [row["name"] for row in find_food("2026-06-25", "2026-06-25")] == ["Nasi Goreng"]


def test_total_on_one_day():
    assert total_spent("2026-06-20", "2026-06-20") == 57000


def test_where_did_i_buy_a_burger():
    assert [row["shop"] for row in find_food("2026-06-19", "2026-06-25", "burger")] == ["Burger Bang"]
