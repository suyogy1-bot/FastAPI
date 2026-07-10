from contextlib import asynccontextmanager
from fastapi import FastAPI, Query, Request, HTTPException
from pathlib import Path
import json
from pydantic import BaseModel
from typing import Optional


# app = FastAPI()

# 1. Define what happens on startup
@asynccontextmanager
async def lifespan(app: FastAPI):
    # This runs ONCE when the server starts
    with open('products.json', 'r') as file:
        # Store the data directly inside the app state
        app.state.products = json.load(file)
    yield
    # This runs when the server stops (if you need to clean up anything)
    app.state.products.clear()

# 2. Pass the lifespan handler to your FastAPI instance
app = FastAPI(lifespan=lifespan)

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

# @app.get('/show')
# def show_products():
#     with open('products.json', 'r') as file:
#         products = json.load(file)
    
#     return products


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
    # 'id': 13,
    # 'category': 'Fridge',
    # 'name': 'default',
    # 'price': 15000,
    # 'in_stock': False, 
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


# DELETE

@app.delete('/delete/{id}')
def delete_item(id: int):
    with open('products.json', 'r') as file:
        products = json.load(file)

        for i in products:
            if i['id'] == id:
                products.remove(i)

                with open('products.json', 'w') as file:
                    json.dump(products, file)
                
                return {'Item Deleted'}
        
        else:
            return {"Item not found"}
        

# Try pagination 

# def get_paginated_data(data_list, page_number, limit):
    
#     start = (page_number - 1) * limit
#     end = start + limit

#     return data_list[start:end]


# sample_data = [
#     {"id": 1, "name": "Item A"},
#     {"id": 2, "name": "Item B"},
#     {"id": 3, "name": "Item C"},
#     {"id": 4, "name": "Item D"},
#     {"id": 5, "name": "Item E"},
#     {"id": 6, "name": "Item F"}
# ]

# page_1 = get_paginated_data(sample_data, page_number=1, limit=2)
# for i in page_1:
#     print(i)

# page_2 = get_paginated_data(sample_data, page_number=2, limit=2)
# for i in page_2:
#     print(i)

# page_3 = get_paginated_data(sample_data, page_number=3, limit=2)
# for i in page_3:
#     print(i)

# page_4 = get_paginated_data(sample_data, page_number=4, limit=2)
# for i in page_4:
#     print(i)

    
# @app.get('/products')
# def read_products(page_number: int, limit: int):

#     start = (page_number - 1) * limit
#     end = start + limit

#     paginated_products = show_products.products[start:end]

#     return paginated_products


@app.get('/products')
def read_products(request: Request, page: int = 1, size: int = 2):
    # 3. Pull the data from the central app state
    products = request.app.state.products
    
    start = (page - 1) * size
    return products[start : start + size]




# ... (Your existing FastAPI(lifespan=lifespan) initialization)

@app.post('/add')
def add_products(request: Request, userProduct: dict):
    try:
        # 1. Grab the current live list from the app state
        oldProducts = request.app.state.products

        # 2. Calculate the next unique ID safely
        if oldProducts:
            max_id = max(product.get('id', 0) for product in oldProducts)
            new_id = max_id + 1
        else:
            new_id = 1

        # 3. Create the new product dictionary with the unique ID at the front
        new_product = {"id": new_id, **userProduct}

        # 4. Append it to our live list (this updates the app state instantly in RAM)
        oldProducts.append(new_product)

        # 5. Save the updated list back to your physical file
        with open('products.json', 'w') as file:
            json.dump(oldProducts, file, indent=4)

        return {
            "status": "success", 
            "message": "Product added successfully", 
            "inserted_id": new_id
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save product: {str(e)}")
    



# ... your existing app and lifespan setup ...

# 1. Define the input fields you want to show up in the Swagger UI
class UpdateProductModel(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = None
    category: Optional[str] = None  # Add whatever fields your products use!
    in_stock: Optional[bool] = None


@app.put('/update/{id}')
def update_product(id: int, updateProduct: UpdateProductModel, request: Request):
    try:
        # 2. Extract the live list from FastAPI's lifespan state
        products = request.app.state.products
        
        # 3. Filter out fields the user left blank in the UI
        # exclude_unset=True makes sure we only update what they actually typed
        update_data = updateProduct.model_dump(exclude_unset=True)
        
        if not update_data:
            raise HTTPException(status_code=400, detail="No update data provided.")

        product_found = False
        
        # 4. Find and update the item directly in memory
        for item in products:
            if item.get('id') == id:
                item.update(update_data)
                product_found = True
                break  # Stop looping once we find it
        
        if not product_found:
            raise HTTPException(status_code=404, detail=f"Product with ID {id} not found.")

        # 5. Save the updated state list back to the physical file
        with open('products.json', 'w') as file:
            json.dump(products, file, indent=4)

        return {"status": "success", "message": f"Product {id} updated successfully"}

    except Exception as e:
        if isinstance(e, HTTPException):
            raise e
        raise HTTPException(status_code=500, detail=str(e))



    





