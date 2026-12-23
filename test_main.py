from fastapi.testclient import TestClient
from main import app
client=TestClient(app)

def test_create_product():
    response=client.post("/products",json={"name":"Laptop","price":50000})
    assert response.status_code==201
    assert response.json()["name"]=="Laptop"

def test_get_products():
    response=client.get("/products")
    assert response.status_code==200
    assert isinstance(response.json(),list)

def test_get_product():
    product=client.post("/products",json={"name":"Mouse","price":500})
    product_id=product.json()["id"]
    response=client.get(f"/products/{product_id}")
    assert response.status_code==200
    assert response.json()["name"]=="Mouse"

def test_update_product():
    product=client.post("/products",json={"name":"Keyboard","price":1000})
    product_id=product.json()["id"]
    response=client.put(f"/products/{product_id}",json={"name":"Keyboard","price":1500})
    assert response.status_code==200
    assert response.json()["price"]==1500

def test_delete_product():
    product=client.post("/products",json={"name":"Mobile","price":20000})
    product_id=product.json()["id"]
    response=client.delete(f"/products/{product_id}")
    assert response.status_code==204
    response=client.get(f"/products/{product_id}")
    assert response.status_code==404