# app.py — The Bridge
# Flask connects Python brain to HTML face

from flask import Flask, jsonify, render_template
from collections import deque
import heapq

app = Flask(__name__)

# ---- Product Catalog (Hash Map) ----
# Key = product ID, Value = product details
products = {
    "PROD001": {"id": "PROD001", "name": "Samsung Galaxy S24",   "category": "Phones",      "price": 85000},
    "PROD002": {"id": "PROD002", "name": "iPhone 15 Pro",         "category": "Phones",      "price": 145000},
    "PROD003": {"id": "PROD003", "name": "MacBook Air M2",        "category": "Laptops",     "price": 165000},
    "PROD004": {"id": "PROD004", "name": "Dell XPS 13",           "category": "Laptops",     "price": 120000},
    "PROD005": {"id": "PROD005", "name": "iPad Pro 12.9",         "category": "Tablets",     "price": 95000},
    "PROD006": {"id": "PROD006", "name": "Sony WH-1000XM5",       "category": "Audio",       "price": 32000},
    "PROD007": {"id": "PROD007", "name": "AirPods Pro 2",         "category": "Audio",       "price": 28000},
    "PROD008": {"id": "PROD008", "name": "Samsung Galaxy Tab S9", "category": "Tablets",     "price": 75000},
    "PROD009": {"id": "PROD009", "name": "USB-C Hub 7-in-1",      "category": "Accessories", "price": 4500},
    "PROD010": {"id": "PROD010", "name": "Sony A7 IV Camera",     "category": "Cameras",     "price": 285000},
}

# ---- Price History per product (Deque sliding window) ----
price_history = {
    "PROD001": [85000, 83000, 87000, 82000, 89000, 84000, 86000, 88000],
    "PROD002": [145000, 142000, 148000, 140000, 150000, 143000, 147000, 145000],
    "PROD003": [165000, 160000, 168000, 155000, 170000, 162000, 166000, 165000],
    "PROD004": [120000, 118000, 122000, 115000, 125000, 119000, 121000, 120000],
    "PROD005": [95000, 93000, 97000, 91000, 99000, 94000, 96000, 95000],
    "PROD006": [32000, 30000, 34000, 29000, 35000, 31000, 33000, 32000],
    "PROD007": [28000, 26000, 30000, 25000, 31000, 27000, 29000, 28000],
    "PROD008": [75000, 73000, 77000, 71000, 79000, 74000, 76000, 75000],
    "PROD009": [4500, 4200, 4800, 4000, 5000, 4300, 4600, 4500],
    "PROD010": [285000, 280000, 290000, 275000, 295000, 282000, 288000, 285000],
}

# ---- Undo Stack ----
undo_stack = []

# ==============================
# ROUTES
# ==============================

# Homepage
@app.route("/")
def home():
    return render_template("index.html")

# ---- Get all products ----
@app.route("/api/products")
def get_products():
    return jsonify(list(products.values()))

# ---- Get one product by ID (Hash Map lookup) ----
@app.route("/api/product/<product_id>")
def get_product(product_id):
    product = products.get(product_id)
    if not product:
        return jsonify({"error": "Product not found"}), 404
    return jsonify(product)

# ---- Rolling metrics for a product (Deque) ----
@app.route("/api/metrics/<product_id>")
def get_metrics(product_id):
    if product_id not in price_history:
        return jsonify({"error": "Not found"}), 404

    WINDOW_SIZE = 5
    window = deque()
    total = 0

    for price in price_history[product_id]:
        window.append(price)
        total += price
        if len(window) > WINDOW_SIZE:
            oldest = window.popleft()
            total -= oldest

    return jsonify({
        "product": products[product_id]["name"],
        "last_5_prices": list(window),
        "highest": max(window),
        "lowest": min(window),
        "average": round(total / len(window), 2),
        "today": price_history[product_id][-1]
    })

# ---- Top 5 most expensive (Heap) ----
@app.route("/api/top")
def get_top():
    price_heap = []
    for pid, p in products.items():
        heapq.heappush(price_heap, (-p["price"], p["name"], pid))

    top5 = []
    for i in range(min(5, len(price_heap))):
        neg_price, name, pid = heapq.heappop(price_heap)
        top5.append({
            "rank": i + 1,
            "name": name,
            "price": -neg_price,
            "id": pid
        })

    return jsonify(top5)

# ---- Price alert (Queue) ----
@app.route("/api/alerts/<product_id>")
def get_alerts(product_id):
    if product_id not in products:
        return jsonify({"error": "Not found"}), 404

    alert_queue = deque()
    current_price = products[product_id]["price"]
    history = price_history[product_id]
    avg = sum(history) / len(history)

    if current_price > avg * 1.05:
        alert_queue.append({
            "type": "HIGH PRICE",
            "message": f"Price is 5% above average — consider a discount",
            "price": current_price
        })
    elif current_price < avg * 0.95:
        alert_queue.append({
            "type": "LOW PRICE",
            "message": f"Price is 5% below average — check supplier cost",
            "price": current_price
        })
    else:
        alert_queue.append({
            "type": "STABLE",
            "message": "Price is stable",
            "price": current_price
        })

    return jsonify(list(alert_queue))

# ---- Update price (Stack for undo) ----
@app.route("/api/update/<product_id>/<int:new_price>")
def update_price(product_id, new_price):
    if product_id not in products:
        return jsonify({"error": "Not found"}), 404

    old_price = products[product_id]["price"]
    undo_stack.append({"id": product_id, "old_price": old_price})
    products[product_id]["price"] = new_price
    price_history[product_id].append(new_price)

    return jsonify({
        "success": True,
        "product": products[product_id]["name"],
        "old_price": old_price,
        "new_price": new_price
    })

# ---- Undo last price change (Stack) ----
@app.route("/api/undo")
def undo():
    if not undo_stack:
        return jsonify({"error": "Nothing to undo"})

    last = undo_stack.pop()
    products[last["id"]]["price"] = last["old_price"]

    return jsonify({
        "success": True,
        "product": products[last["id"]]["name"],
        "restored_price": last["old_price"]
    })

# ---- Merge Sort — sort products by price ----
@app.route("/api/sorted")
def get_sorted():
    product_list = list(products.values())

    def merge_sort(lst):
        if len(lst) <= 1:
            return lst
        mid = len(lst) // 2
        left = merge_sort(lst[:mid])
        right = merge_sort(lst[mid:])
        return merge(left, right)

    def merge(left, right):
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i]["price"] <= right[j]["price"]:
                result.append(left[i]); i += 1
            else:
                result.append(right[j]); j += 1
        result += left[i:]
        result += right[j:]
        return result

    return jsonify(merge_sort(product_list))

# ---- Binary Search — find product by ID ----
@app.route("/api/search/<product_id>")
def search(product_id):
    sorted_ids = sorted(products.keys())

    low = 0
    high = len(sorted_ids) - 1

    while low <= high:
        mid = (low + high) // 2
        if sorted_ids[mid] == product_id:
            return jsonify(products[sorted_ids[mid]])
        elif sorted_ids[mid] < product_id:
            low = mid + 1
        else:
            high = mid - 1

    return jsonify({"error": "Product not found"})

# ---- Start server ----
if __name__ == "__main__":
    print("StockIQ starting...")
    print("Open: http://localhost:5000")
    app.run(debug=True)