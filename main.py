# Input: Query Parameter keyword(str), max_price(float)
# Output: Danh sách thỏa mãn điều kiện

from fastapi import FastAPI, HTTPException

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]

@app.get("/products")
def search_and_filter_products(keyword: str | None = None, max_price: float | None = None):
    # Xử lý bẫy dữ liệu
    if max_price is not None and max_price < 0:
        raise HTTPException(status_code=400, detail="max_price không được âm")
        
    result = products
    
    # Lọc theo keyword (không phân biệt hoa/thường)
    if keyword:
        result = [p for p in result if keyword.lower() in p["name"].lower()]
        
    # Lọc theo max_price
    if max_price is not None:
        result = [p for p in result if p["price"] <= max_price]
        
    return result

# Lụm nha <3