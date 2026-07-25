# StockIQ — E-Commerce Price Intelligence Engine
### DSA Project · Theme C (C2 + C3 + C5) · Chapter 23 System Design

## Problem Statement
E-commerce platforms need to track thousands of product prices in real time,
notify users when prices drop, and serve product data at high speed.
StockIQ is the backend intelligence engine that powers those features.

## Youtube link:https://youtu.be/9uTAkZ5RV1U?si=jNLixLPXQsVVvm6c
## How to Run
pip install flask
py app.py
Open browser: http://localhost:5000

## Data Structures Used
| Structure | Used For | Speed |
|---|---|---|
| Hash Map | Product lookup | O(1) |
| Deque | 5-day price window | O(1) |
| Heap | Top-K expensive products | O(log n) |
| Queue | Price alert notifications | O(1) |
| Stack | Undo price changes | O(1) |
| Merge Sort | Sort products by price | O(n log n) |
| Binary Search | Find product by ID | O(log n) |

## Chapter 23 — Five Step Design
1. Use Cases — price updates, alerts, metrics, cache, undo
2. Constraints — 10k+ products, real-time updates, O(1) lookups
3. Basic Design — Flask API + DSA engine + HTML dashboard
4. Bottlenecks — alert scanning O(k), cache misses
5. Scalability — Redis cache, time-series DB, load balancer

## Files
- README.md — This file
- app.py — Flask server + all DSA logic
- main.py — DSA concepts demo
- test.py — 24 test cases (all passing)
- templates/index.html — Web dashboard


## Team Roles
| Role | Member |
|---|---|
| Team Lead,System Design Lead |Candice Kendi BIT/2024/54724|
| DSA Lead,Backend Dev,Frontend Dev |Kihara Wanderi BIT/2024/58742|
| Testing Lead |Muriithi Mary BIT/2024/52919|
| Documentation,Performance |Lynn Njambi BIT/2025/42443|
| Demo/Video,Integrator |Esther Mwangi BIT/2025/41193|

## Test Results
24/24 tests passing 

## References
- Hemant Jain — Data Structures and Algorithms Made Easy
- Flask Documentation
- Python collections module
