# Part 1 - Order Analytics  (Lectures 01-02: Python basics and lists)
from data import *

print("=" * 50)
print("PART 1 - ORDER ANALYTICS")
print("=" * 50)

# Each order is a tuple: (order_id, customer, district, items, price)
# so order[0] = id, order[1] = customer, order[2] = district,
#    order[3] = items, order[4] = price

# ---- a. total revenue and average order price ----
total = 0
for order in ORDERS:
    total = total + order[4]
average = total / len(ORDERS)

print("\na. Revenue")
print("   Total revenue :", total, "EGP")
print("   Average price :", round(average, 2), "EGP")

# ---- b. number of orders for each district (dictionary) ----
orders_per_district = {}
for order in ORDERS:
    district = order[2]
    if district in orders_per_district:
        orders_per_district[district] = orders_per_district[district] + 1
    else:
        orders_per_district[district] = 1

print("\nb. Number of orders for each district")
for district in orders_per_district:
    print("  ", district, ":", orders_per_district[district])

# ---- c. customer who spent the most in total ----
spent = {}                      # customer -> total money
for order in ORDERS:
    customer = order[1]
    if customer in spent:
        spent[customer] = spent[customer] + order[4]
    else:
        spent[customer] = order[4]

best_customer = ""
best_amount = 0
for customer in spent:
    if spent[customer] > best_amount:
        best_amount = spent[customer]
        best_customer = customer

print("\nc. Top customer")
print("   ", best_customer, "spent", best_amount, "EGP")

# ---- d. IDs of all orders above 250 EGP (list comprehension) ----
big_orders = [order[0] for order in ORDERS if order[4] > 250]

print("\nd. IDs of orders above 250 EGP")
print("   ", big_orders)


# ---- e. the 3 most expensive orders (highest to lowest) ----
def get_price(order):
    return order[4]

sorted_orders = ORDERS.copy()                 # copy, so ORDERS is not changed
sorted_orders.sort(key=get_price, reverse=True)
top3 = sorted_orders[:3]

print("\ne. The 3 most expensive orders (highest to lowest)")
for order in top3:
    print("   Order", order[0], "-", order[1], "-", order[2], "-", order[4], "EGP")
