from fastapi import FastAPI
from pydantic import BaseModel
from app.model_loader import generate_text , load_model 
import json


app = FastAPI(title="FastApi Inference pipeline", description="Text generation using Hugging face model")

class PromptRequest(BaseModel):
    prompt: str

@app.on_event("startup")
async def startup_event():
    load_model()

@app.get("/")
def read_root():
    return {"message":"Welcome to your FastApi inference"}

@app.get("/about")
def about():
    return {"title":"FastApi with HuggingFace", "message":"Using an FastApi with Hugging face model implement inference pipeline"}

@app.post("/generate")
def generate_text_from_prompt(request: PromptRequest):
    result = generate_text(request.prompt)
    return {"generated_text": result}


class Item(BaseModel):
    id: int
    name: str
    description: str

db = []

@app.post("/items/")
def create_item(item: Item):
    db.append(item)
    return item

@app.get("/items/{item_id}")
def read_item(item_id: int):
    for item in db:
        if item.id == item_id:
            return item
    return {"error": "Item not found"}

@app.put("/items/{item_id}")
def update_item(item_id: int, updated_item: Item):
    for idx, item in enumerate(db):
        if item.id == item_id:
            db[idx] = updated_item
            return updated_item
    return {"error": "Item not found"}

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    for idx, item in enumerate(db):
        if item.id == item_id:
            db.pop(idx)
            return {"message": "Item deleted"}
    return {"error": "Item not found"}
