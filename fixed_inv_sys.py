import json
import logging
from datetime import datetime

# Global variable
stock_data = {}

def add_item(item="default", qty=0, logs=None):
    # clearing logs default mutable argument issue
    if logs is None:
        logs = []
    # adding input validation
    if not item:
        return
    if not isinstance(item, str) or not isinstance(qty, int):
        print("Invalid input types for item or quantity")
        return
    stock_data[item] = stock_data.get(item, 0) + qty
    logs.append(f"{datetime.now()}: Added {qty} of {item}") # using f-strings

def remove_item(item, qty):
    # adding input validation
    if not item:
        return
    if not isinstance(item, str) or not isinstance(qty, int):
        print("Invalid input types for item or quantity")
        return
    try:
        stock_data[item] -= qty
        if stock_data[item] <= 0:
            del stock_data[item]
    except KeyError:
        logging.exception("No item to remove")
        pass
    except:
        # log the exception instead of silent
        logging.exception("Error removing item") 
        pass

def get_qty(item):
    return stock_data[item]

def load_data(file="inventory.json"):
    with open(file, "r", encoding="utf-8") as f:
        global stock_data
        stock_data = json.loads(f.read())

def save_data(file="inventory.json"):
    with open(file, "w", encoding="utf-8") as f:
        f.write(json.dumps(stock_data))

def print_data():
    print("Items Report")
    for i in stock_data:
        print(i, "->", stock_data[i])

def check_low_items(threshold=5):
    result = []
    for i in stock_data:
        if stock_data[i] < threshold:
            result.append(i)
    return result

def main():
    add_item("apple", 10)
    add_item("banana", -2)
    add_item(123, "ten")  # invalid types, no check
    remove_item("apple", 3)
    remove_item("orange", 1)
    print("Apple stock:", get_qty("apple"))
    print("Low items:", check_low_items())
    save_data()
    load_data()
    print_data()
    print('eval used')  # not dangerous anymore

main()
