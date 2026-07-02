from fastapi import FastAPI
from pathlib import Path
import json

app = FastAPI()

@app.get("/") # Endpoint or route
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
    


# with open('products.json', 'r') as file:
#         products = json.load(file)

# new_data = {
#     'id': 13,
#     'category': 'Fridge',
#     'name': 'default',
#     'price': 15000,
#     'in_stock': False, 
# }

# products.append(new_data)

# with open('products.json', 'w') as file:
#     json.dump(products, file, indent=4)

# Creating a post route which will add new data in json.


# max = 9+1 = 10
# newid = max([i['id']])


@app.post('/add')
def add_products(userProduct: dict):
    try:
        with open('products.json', 'r') as file:
            oldProducts = json.load(file)

        oldProducts.append(userProduct)

        with open('products.json', 'w') as file:
            json.dump(oldProducts, file, indent=4)
    except Exception as e:
        return {"status": "error", "message": str(e)}
    



# PUT -> Update values
# id = 5
# with open('products.json', 'r') as file:
#     products = json.load(file)

# updated_Product = {
#     'id': 5,
#     'category': 'Fridge',
#     'name': 'default',
#     'price': 15000,
#     'in_stock': False, 
# }

# for i in products:
#     if i['id'] == id:
#         i.update(updated_Product)
#         print(i)
#         break
    
@app.put('/update/{id}')
def update_product(id: int, updateProduct: dict):
    with open('products.json', 'r') as file:
        products = json.load(file)

        for i in products:
            if i['id'] == id:
                i.update(updateProduct)
                print(i)

        with open('products.json', 'w') as file:
            json.dump(products, file)








    





