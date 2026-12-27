from datetime import date

from pydantic import BaseModel, Field

class Item(BaseModel):
    name: str
    price: int = Field(description='Whole rupiah for this line: 45.000 is 45000')


class Receipt(BaseModel):
    shop: str
    day: date
    items: list[Item]
    total: int = Field(description='What was paid in the end, in whole rupiah')
