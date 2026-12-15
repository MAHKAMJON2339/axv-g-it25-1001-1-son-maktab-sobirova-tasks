# Loyiha: FastAPI TaskFlow Microservice — Sobirova Xumoroy Gʻulom qizi
# Guruh: G-IT25-1001 (1-son maktab) (10-sinf)

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="FastAPI TaskFlow Microservice — Sobirova Xumoroy Gʻulom qizi", version="1.0.0")
ITEMS = []

class ItemIn(BaseModel):
    title: str
    note: str = ""

@app.get("/health")
def health():
    return {"status": "ok", "author": "Sobirova Xumoroy Gʻulom qizi", "domain": "tasks"}

@app.get("/api/tasks")
def list_items():
    return ITEMS

@app.post("/api/tasks", status_code=201)
def create_item(item: ItemIn):
    rec = {"id": len(ITEMS) + 1, **item.model_dump()}
    ITEMS.append(rec)
    return rec
