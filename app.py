from fastapi import FastAPI
from pathlib import Path
import json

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


# Create a function that loads the json file in read mode.

@app.get('/show')
def show_products():
    with open('products.json', 'r') as file:
        products = json.load(file)
    
    return products


@app.get('/show/{id}')
def getby_id(id: int):
    with open('products.json', 'r') as file:
        products = json.load(file)

        for i in products:
            if i['id'] == id:
                return i
            
        return {"detail": "Product not found"}
    


with open('products.json', 'r') as file:
        products = json.load(file)

new_data = {
    'id': 12,
    'category': 'AC',
    'name': 'default',
    'price': 30000,
    'in_stock': True, 
}

products.append(new_data)

with open('products.json', 'w') as file:
    json.dump(products, file, indent=4)



