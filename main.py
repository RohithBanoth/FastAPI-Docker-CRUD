from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
from itertools import count
app=FastAPI(title="Product CRUD API")
products={}
product_ids=count(1)

class Product(BaseModel):
    name:str=Field(min_length=1)
    price:int=Field(gt=0)

@app.post("/products",status_code=201)
def create_product(data:Product):
    product_id=next(product_ids)
    products[product_id]={"id":product_id,"name":data.name,"price":data.price}
    return products[product_id]

@app.get("/health")
def health_check():
    return {"status":"healthy"}

@app.get("/products")
def get_products():
    return list(products.values())

@app.get("/products/{product_id}")
def get_product(product_id:int):
    if product_id not in products:
        raise HTTPException(status_code=404,detail="Product not found")
    return products[product_id]

@app.put("/products/{product_id}")
def update_product(product_id:int,data:Product):
    if product_id not in products:
        raise HTTPException(status_code=404,detail="Product not found")
    products[product_id]={"id":product_id,"name":data.name,"price":data.price}
    return products[product_id]

@app.delete("/products/{product_id}",status_code=204)
def delete_product(product_id:int):
    if product_id not in products:
        raise HTTPException(status_code=404,detail="Product not found")
    del products[product_id]