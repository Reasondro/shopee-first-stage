from datetime import date, timedelta
import sys

from PIL import Image, ImageDraw, ImageFont

day: date = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date.today() - timedelta(days=1)
text:str = f"""BURGER BANG - Kemang
Order date: {day:%d %B %Y}

1x Hamburger            45.000
1x French Fries         18.000
2x Iced Tea             16.000

Subtotal                79.000
Delivery fee            10.000
Discount               -12.000
TOTAL               Rp 77.000"""

picture= Image.new("RGB", (620, 480), "white")
font = ImageFont.load_default(size=24)
for number, line in enumerate(text.split("\n")):
    name, _, price = line.partition("   ")
    draw = ImageDraw.Draw(picture)
    draw.text((30, 30 + number * 38), name, "black", font)
    draw.text((590, 30 + number * 38), price.strip(), "black", font, anchor="ra")
picture.save("sample.png")
print("sample.png, a receipt from", day)
