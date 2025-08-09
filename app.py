from flask import Flask, render_template, request, redirect, url_for, session
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev_key")

# Productos de ejemplo
PRODUCTS = [
    {"id": 1, "name": "Impresión 3D - Figura", "price": 1500, "image": "/static/img/product1.jpg"},
    {"id": 2, "name": "Llavero personalizado", "price": 500, "image": "/static/img/product2.jpg"},
    {"id": 3, "name": "Soporte para celular", "price": 800, "image": "/static/img/product3.jpg"},
]

@app.route("/")
def home():
    return render_template("index.html", products=PRODUCTS)

@app.route("/add_to_cart/<int:product_id>")
def add_to_cart(product_id):
    cart = session.get("cart", [])
    for product in PRODUCTS:
        if product["id"] == product_id:
            cart.append(product)
            break
    session["cart"] = cart
    return redirect(url_for("home"))

@app.route("/cart")
def cart():
    cart = session.get("cart", [])
    total = sum(item["price"] for item in cart)
    return render_template("cart.html", cart=cart, total=total)

if __name__ == "__main__":
    app.run(debug=True)
