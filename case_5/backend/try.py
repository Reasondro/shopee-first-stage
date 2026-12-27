# from receipts import Item, Receipt

from datetime import date

from PIL import Image
from reader import read_text,to_receipt
from receipts import Item, Receipt, connect, save
from assistant import TOOLS, instructions

# receipt: Receipt = Receipt(shop="Burger Bang", day=date(2026, 6, 20), total=57000, items=[Item(name="Hamburger", price=45000)])
# print(receipt.day, receipt.items[0].name)

receipt = to_receipt(read_text(Image.open('sample.png')))
save(receipt)
print('saved:', receipt.shop, receipt.day, receipt.total)


# save(receipt)
# print([dict(row) for row in connect().execute("SELECT * FROM receipt")])
# print([dict(row) for row in connect().execute("SELECT * FROM item")])

# print(read_text(Image.open("sample.png")))
# BURGER BANG - Kemang
# Order date: 26 December 2026
#
# 1x Hamburger        45.000
# 1x French Fries        18.000
# 2x Iced Tea         16.000
#
# Subtotal          79.000
# Delivery fee         10.000
# Discount        -12.000
# TOTAL         Rp 77.000

print([tool["function"]["name"] for tool in TOOLS])
print(instructions())
