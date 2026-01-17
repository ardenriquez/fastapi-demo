from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    id: int
    name: str

fake_db = {
    1: {"id": 1, "name": "item 1"},
    2: {"id": 2, "name": "item 2"}
}

@app.get("/items/{item_id}")
def read_item(item_id: int):
    return fake_db.get(item_id)
