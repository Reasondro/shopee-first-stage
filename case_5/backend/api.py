from assistant import ask
from fastapi import FastAPI, UploadFile
from PIL import Image
from pydantic import BaseModel
from reader import read_text, to_receipt
from receipts import Receipt, save

app: FastAPI = FastAPI()

class Question(BaseModel):
    text: str

@app.post("/api/read")
def read(photo: UploadFile) -> Receipt:
    return to_receipt(read_text(Image.open(photo.file)))

@app.post("/api/receipts")
def add(receipt: Receipt) -> Receipt:
    save(receipt)
    return receipt

@app.post("/api/ask")
def answer(question: Question) -> dict[str, str]:
    return {"answer": ask(question.text)}

app.frontend("/", directory="../frontend/dist")  # ? the finished page, after "bun run build"
