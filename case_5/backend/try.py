# from receipts import Item, Receipt

from datetime import date

from receipts import Item, Receipt

receipt: Receipt = Receipt(shop="Burger Bang", day=date(2026, 6, 20), total=57000, items=[Item(name="Hamburger", price=45000)])
print(receipt.day, receipt.items[0].name)
