# app.py

from fastapi import FastAPI, HTTPException
from pathlib import Path
import json
import os

app = FastAPI()

@app.get("/")
def home():
    return {"status": "Hello bolo!"}

@app.get("/bolo")
def home2():
    return {"status": "Hello bolo with bolo path!"}

@app.get("/name")
def name():
    return {"status": "Hello Suyog!"}


def load_products():
    """Safely load products from products.json."""
    if not os.path.exists("products.json"):
        return []

    with open("products.json", "r") as file:
        content = file.read().strip()
        if not content:
            return []

    with open("products.json", "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            raise HTTPException(status_code=500, detail="products.json is not valid JSON")


@app.get("/show")
def show_products():
    products = load_products()
    return products


@app.get("/show/{id}")
def getby_id(id: int):
    products = load_products()

    for p in products:
        if p["id"] == id:
            return p

    return {"detail": "Product not found"}


if __name__ == "__main__":
    # Optional: one-time script to add a product
    with open("products.json", "r") as file:
        products = json.load(file)

    new_data = {
        "id": 10,
        "category": "Charger",
        "name": "default",
        "price": 500,
        "in_stock": False,
    }

    products.append(new_data)

    with open("products.json", "w") as file:
        json.dump(products, file, indent=4)
