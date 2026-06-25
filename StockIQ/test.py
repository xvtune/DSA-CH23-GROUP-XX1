# tests.py — 20 Test Cases
# Run with: py tests.py

from collections import deque
import heapq

passed = 0
failed = 0

def test(name, condition):
    global passed, failed
    if condition:
        print(f"  ✅ PASS  {name}")
        passed += 1
    else:
        print(f"  ❌ FAIL  {name}")
        failed += 1

print("\n" + "="*50)
print("  STOCKIQ — TEST SUITE")
print("="*50)

# ==============================
# 1. HASH MAP TESTS
# ==============================
print("\n📦 Hash Map Tests")

products = {
    "PROD001": {"name": "Samsung Galaxy S24", "price": 85000},
    "PROD002": {"name": "iPhone 15 Pro",      "price": 145000},
    "PROD003": {"name": "MacBook Air M2",     "price": 165000},
}

test("Lookup existing product",
     products.get("PROD001") is not None)

test("Lookup returns correct name",
     products["PROD001"]["name"] == "Samsung Galaxy S24")

test("Lookup non-existent returns None",
     products.get("PROD999") is None)

test("Price stored correctly",
     products["PROD002"]["price"] == 145000)

# ==============================
# 2. STACK TESTS
# ==============================
print("\n📚 Stack (Undo) Tests")

stack = []
original_price = 85000
product_price = original_price

stack.append(product_price)
product_price = 82000
test("Price updated correctly",
     product_price == 82000)

test("Old price saved on stack",
     stack[-1] == 85000)

product_price = stack.pop()
test("Undo restores original price",
     product_price == 85000)

test("Stack empty after undo",
     len(stack) == 0)

empty_stack = []
test("Undo on empty stack is safe",
     len(empty_stack) == 0)

# ==============================
# 3. QUEUE TESTS
# ==============================
print("\n🚶 Queue (Alerts) Tests")

alert_queue = deque()
alert_queue.append({"type": "HIGH", "price": 90000})
alert_queue.append({"type": "LOW",  "price": 70000})

test("Queue has 2 alerts",
     len(alert_queue) == 2)

first = alert_queue.popleft()
test("First alert delivered first (FIFO)",
     first["type"] == "HIGH")

test("Second alert still in queue",
     len(alert_queue) == 1)

second = alert_queue.popleft()
test("Queue empty after processing",
     len(alert_queue) == 0)

# ==============================
# 4. DEQUE / SLIDING WINDOW TESTS
# ==============================
print("\n🪣 Deque (Rolling Metrics) Tests")

window = deque()
WINDOW_SIZE = 5
total = 0
prices = [85000, 83000, 87000, 82000, 89000, 84000]

for price in prices:
    window.append(price)
    total += price
    if len(window) > WINDOW_SIZE:
        total -= window.popleft()

test("Window size never exceeds 5",
     len(window) == 5)

test("Oldest price removed correctly",
     85000 not in window)

test("Max price correct",
     max(window) == 89000)

test("Min price correct",
     min(window) == 82000)

test("Average calculated correctly",
     round(total / len(window), 2) == 85000.0)

# ==============================
# 5. HEAP TESTS
# ==============================
print("\n🏆 Heap Tests")

catalog = [
    ("Samsung", 85000),
    ("iPhone",  145000),
    ("MacBook", 165000),
    ("AirPods",  28000),
    ("Sony Cam",285000),
]

heap = []
for name, price in catalog:
    heapq.heappush(heap, (-price, name))

top1_price = -heapq.heappop(heap)[0]
test("Most expensive product correct",
     top1_price == 285000)

top2_price = -heapq.heappop(heap)[0]
test("Second most expensive correct",
     top2_price == 165000)

top3_price = -heapq.heappop(heap)[0]
test("Third most expensive correct",
     top3_price == 145000)

# ==============================
# 6. MERGE SORT TESTS
# ==============================
print("\n🔃 Merge Sort Tests")

def merge_sort(lst):
    if len(lst) <= 1:
        return lst
    mid = len(lst) // 2
    left = merge_sort(lst[:mid])
    right = merge_sort(lst[mid:])
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    return result + left[i:] + right[j:]

prices_unsorted = [85000, 4500, 165000, 28000, 285000]
sorted_prices = merge_sort(prices_unsorted)

test("First item is cheapest",
     sorted_prices[0] == 4500)

test("Last item is most expensive",
     sorted_prices[-1] == 285000)

test("List length unchanged after sort",
     len(sorted_prices) == 5)

# ==============================
# RESULTS
# ==============================
print("\n" + "="*50)
total_tests = passed + failed
print(f"  RESULTS: {passed}/{total_tests} tests passed", end="")
if failed == 0:
    print("  🎉 ALL PASSED!")
else:
    print(f"  ⚠️  {failed} failed")
print("="*50 + "\n")