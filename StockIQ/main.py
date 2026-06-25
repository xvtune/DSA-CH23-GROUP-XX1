from flask import Flask, jsonify, render_template
from collections import deque
import heapq

app = Flask(__name__)

products = {
    "PROD001": {"id": "PROD001", "name": "Samsung Galaxy S24",   "category": "Phones",      "price": 85000},
    "PROD002": {"id": "PROD002", "name": "iPhone 15 Pro",        "category": "Phones",      "price": 145000},
    "PROD003": {"id": "PROD003", "name": "MacBook Air M2",       "category": "Laptops",     "price": 165000},
    "PROD004": {"id": "PROD004", "name": "Dell XPS 13",          "category": "Laptops",     "price": 120000},
    "PROD005": {"id": "PROD005", "name": "Sony A7 IV Camera",    "category": "Cameras",     "price": 285000},
}

price_history = {
    "PROD001": [85000, 83000, 87000, 82000, 89000, 84000, 86000, 88000],
    "PROD002": [145000, 142000, 148000, 140000, 150000, 143000, 147000, 145000],
    "PROD003": [165000, 160000, 168000, 155000, 170000, 162000, 166000, 165000],
    "PROD004": [120000, 118000, 122000, 115000, 125000, 119000, 121000, 120000],
    "PROD005": [285000, 280000, 290000, 275000, 295000, 282000, 288000, 285000],
}

undo_stack = []

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/products")
def get_products():
    return jsonify(list(products.values()))

@app.route("/api/metrics/<product_id>")
def get_metrics(product_id):
    WINDOW_SIZE = 5
    window = deque()
    total = 0
    for price in price_history[product_id]:
        window.append(price)
        total += price
        if len(window) > WINDOW_SIZE:
            total -= window.popleft()
    return jsonify({
        "product": products[product_id]["name"],
        "last_5_prices": list(window),
        "highest": max(window),
        "lowest": min(window),
        "average": round(total / len(window), 2),
        "today": price_history[product_id][-1]
    })

@app.route("/api/top")
def get_top():
    heap = []
    for pid, p in products.items():
        heapq.heappush(heap, (-p["price"], p["name"], pid))
    top5 = []
    for i in range(min(5, len(heap))):
        neg_price, name, pid = heapq.heappop(heap)
        top5.append({"rank": i+1, "name": name, "price": -neg_price})
    return jsonify(top5)

@app.route("/api/update/<product_id>/<int:new_price>")
def update_price(product_id, new_price):
    old_price = products[product_id]["price"]
    undo_stack.append({"id": product_id, "old_price": old_price})
    products[product_id]["price"] = new_price
    return jsonify({"success": True, "old_price": old_price, "new_price": new_price})

@app.route("/api/undo")
def undo():
    if not undo_stack:
        return jsonify({"error": "Nothing to undo"})
    last = undo_stack.pop()
    products[last["id"]]["price"] = last["old_price"]
    return jsonify({"success": True, "restored_price": last["old_price"]})

@app.route("/api/sorted")
def get_sorted():
    def merge_sort(lst):
        if len(lst) <= 1:
            return lst
        mid = len(lst) // 2
        left = merge_sort(lst[:mid])
        right = merge_sort(lst[mid:])
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i]["price"] <= right[j]["price"]:
                result.append(left[i]); i += 1
            else:
                result.append(right[j]); j += 1
        return result + left[i:] + right[j:]
    return jsonify(merge_sort(list(products.values())))

@app.route("/api/search/<product_id>")
def search(product_id):
    sorted_ids = sorted(products.keys())
    low, high = 0, len(sorted_ids) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_ids[mid] == product_id:
            return jsonify(products[sorted_ids[mid]])
        elif sorted_ids[mid] < product_id:
            low = mid + 1
        else:
            high = mid - 1
    return jsonify({"error": "Not found"})

if __name__ == "__main__":
    print("StockIQ starting...")
    print("Open: http://localhost:5000")
    app.run(debug=True)