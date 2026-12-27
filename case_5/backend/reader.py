from PIL import Image
from rapidocr import RapidOCR
from typing import cast
from rapidocr.utils.output import RapidOCROutput
import sys
from llm import MODEL, client
from receipts import Receipt

ocr: RapidOCR = RapidOCR()

def read_text(picture: Image.Image) -> str:
    result: RapidOCROutput = cast(RapidOCROutput, ocr(picture.convert('RGB')))
    return result.to_markdown()  # ? keeps a food and its price on the same line

def to_receipt(text: str) -> Receipt | None:
    """The model sorts the text into the fields of a Receipt."""
    reply = client.chat.completions.parse(
        model=MODEL,
        messages=[
            {"role": "system", "content": "Turn this food receipt into data. Items are only food and drinks, not fees."},
            {"role": "user", "content": text},
        ],
        response_format=Receipt,
    )
    return reply.choices[0].message.parsed

if __name__ == "__main__":
    text:str = read_text(Image.open(sys.argv[1]))
    print(text)
    print(to_receipt(text))
