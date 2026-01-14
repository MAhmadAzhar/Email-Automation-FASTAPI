from fastapi import FastAPI
from pydantic import BaseModel
from email_service import send_email

app = FastAPI(title="Order Email System")

# Dummy product catalog
PRODUCTS = {
    "p1": {"name": "Wireless Headphones", "price": 50},
    "p2": {"name": "Smart Watch", "price": 80},
    "p3": {"name": "USB-C Charger", "price": 15},
    "p4": {"name": "HP Laptop Charger", "price": 60},
    "p5": {"name": "Screen Protector", "price": 7}
}

class Order(BaseModel):
    name: str
    email: str
    product_id: str
    quantity: int
    address: str

@app.post("/order")
def place_order(order: Order):

    product = PRODUCTS.get(order.product_id)
    if not product:
        return {"error": "Invalid product ID"}

    total_price = product["price"] * order.quantity

    email_body = f"""
Hello {order.name},

Your order has been confirmed successfully.

Order Details:
Product: {product['name']}
Quantity: {order.quantity}
Price (each): ${product['price']}
Total Amount: ${total_price}

Shipping Address:
{order.address}

Thank you for shopping with us.

— OozZ Store

Please do not reply to this email. This is an auto-generated email.
"""

    send_email(
        to_email=order.email,
        subject="Order Confirmation",
        content=email_body
    )

    return {
        "status": "Order placed and confirmation email sent",
        "product": product["name"],
        "total_price": total_price
    }
