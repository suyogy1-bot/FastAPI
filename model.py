from pydantic import BaseModel, Field, field_validator, model_validator
from typing import Optional

class Product(BaseModel): #Pydantic Model.
    id          : int = Field(...)
    name        : str = Field(..., min_length=10)
    price       : int = Field(..., gt=0, description="Paisa 0 se chota mat dena .")
    category    : str 
    is_available: bool
    description : Optional[str] = None

    #sirf ek field pe lagta hai.
    @field_validator('name')
    @classmethod
    def clean_name(cls, name):
        return name.title()
    

    # @model_validator()
    # def validate_item():
    #     pass

obj = Product(id=1, name='PaNEER Tikka', price=400,category="Food", is_available=True)
# print(obj)

#1. model_dump      -> Inside of Python
#2. model_dump_json -> output/website pe data show krwana hai

print(obj.model_dump())

print(obj.model_dump_json())