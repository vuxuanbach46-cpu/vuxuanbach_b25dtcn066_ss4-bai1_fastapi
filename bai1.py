from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000},
]


@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    return {"message": "Không tìm thấy sản phẩm"}


#  gọi GET /products/1 bị lỗi vì đang viết /products/product_id" đây là đường dẫn cố định nếu thay 1 vào thì sẽ báo không tìm thấy
# dòng khai báo path parameter là @app.get("/products/product_id")
# @app.get("/products/product_id") đây không phải path parameter vì phải đặt trong dấu ngoặc
