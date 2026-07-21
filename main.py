from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel): # Pydantic Model/Class
    name : str
    price : float


class Store:
    data = {}
    next_id = 1

@app.post('/create')
def create_item(item: Item): # item -> Pydantic object
    Store.data[Store.next_id] = item

    # Store is our class
    # data is our empty dictionary
    # next_id is our key
    # item is our values given by user
    # The item data is coming from user so we will unpack it.
    
    return {'id': Store.next_id, **item.model_dump()}
