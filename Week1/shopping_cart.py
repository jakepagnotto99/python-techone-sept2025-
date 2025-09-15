"""
🛒 Shopping Cart System

This is a simple shopping cart program that supports adding/removing items,
calculating totals (with optional discounts), and printing a formatted receipt.

Functions:
- add_item(cart, name, price, qty=1)         → add item(s) to the cart
- remove_item(cart, name, qty=1)             → remove quantity, deletes item if qty <= 0
- calculate_total(cart, discount=0.0)        → calculate final price with optional % discount
- summary(cart, discount=0.0)                → print a neat receipt

Cart shape (dictionary):
cart = {
    "Bananas": {"price": 0.79, "qty": 3},
    "Eggs": {"price": 2.99, "qty": 12},
    ...
}

Quick Start (example):
----------------------
>>> cart = {}
>>> add_item(cart, "bananas", 0.79, 3)
➕ Added 3 x Bananas @ $0.79

>>> add_item(cart, "eggs", 2.99, 2)
➕ Added 2 x Eggs @ $2.99

>>> remove_item(cart, "eggs", 1)
➖ Removed 1 x Eggs. Remaining: 1

>>> print(summary(cart, discount=0.10))
🧾 Receipt
------------------------------
Bananas          x3  @ $  0.79  =  $   2.37
Eggs             x1  @ $  2.99  =  $   2.99
------------------------------
Subtotal:           $   5.36
Discount (10%): -$   0.54
TOTAL:              $   4.82
"""

from typing import Dict

# Define the cart type:
# Cart = { "Item Name": {"price": float, "qty": int}, ... }
Cart = Dict[str, Dict[str, float | int]]


def add_item(cart: Cart, name: str, price: float, qty: int = 1) -> None:
    """
    Add an item to the cart. If it already exists, update its quantity and price.

    Args:
        cart (Cart): The shopping cart dictionary
        name (str): Item name
        price (float): Price per item
        qty (int, optional): Quantity to add (default = 1)

    Returns:
        None

    Behavior:
        - If the item exists, increases quantity and updates to latest price.
        - If not, creates a new entry.

    Example:
        >>> cart = {}
        >>> add_item(cart, "bananas", 0.79, 3)
        ➕ Added 3 x Bananas @ $0.79
    """
    name = name.strip().title()
    if name in cart:
        cart[name]["qty"] = int(cart[name]["qty"]) + int(qty)
        cart[name]["price"] = float(price)  # latest price wins (simple rule)
    else:
        cart[name] = {"price": float(price), "qty": int(qty)}
    print(f"➕ Added {qty} x {name} @ ${price:.2f}")


def remove_item(cart: Cart, name: str, qty: int = 1) -> bool:
    """
    Remove a certain quantity of an item from the cart.
    Deletes the item entirely if quantity <= 0 after removal.

    Args:
        cart (Cart): The shopping cart dictionary
        name (str): Item name
        qty (int, optional): Quantity to remove (default = 1)

    Returns:
        bool: True if removal succeeded, False if item not in cart

    Example:
        >>> cart = {"Eggs": {"price": 2.99, "qty": 2}}
        >>> remove_item(cart, "eggs", 1)
        ➖ Removed 1 x Eggs. Remaining: 1
        True
    """
    name = name.strip().title()
    if name not in cart:
        print(f"⚠️  {name} not in cart.")
        return False
    cart[name]["qty"] = int(cart[name]["qty"]) - int(qty)
    if cart[name]["qty"] <= 0:
        del cart[name]
        print(f"🗑️  Removed {name} from cart.")
    else:
        print(f"➖ Removed {qty} x {name}. Remaining: {cart[name]['qty']}")
    return True


def calculate_total(cart: Cart, discount: float = 0.0) -> float:
    """
    Calculate total price of the cart after applying discount.

    Args:
        cart (Cart): The shopping cart dictionary
        discount (float, optional): Discount percentage as decimal (0.10 = 10%). Default = 0.0

    Returns:
        float: Final total (rounded to 2 decimals)

    Behavior:
        - Clamps discount between 0.0 and 1.0.
        - Ensures negative totals are clamped to 0.00.

    Example:
        >>> cart = {"Bananas": {"price": 0.79, "qty": 3}}
        >>> calculate_total(cart, discount=0.10)
        2.13
    """
    subtotal = sum(float(v["price"]) * int(v["qty"]) for v in cart.values())
    discount = max(0.0, min(1.0, float(discount)))  # clamp to [0, 1]
    total = subtotal * (1.0 - discount)
    return round(max(total, 0.0), 2)


def summary(cart: Cart, discount: float = 0.0) -> str:
    """
    Generate and return a formatted receipt of the cart.

    Args:
        cart (Cart): The shopping cart dictionary
        discount (float, optional): Discount percentage as decimal (e.g., 0.15 for 15%). Default = 0.0

    Returns:
        str: Receipt-style formatted string

    Example:
        >>> cart = {"Bananas": {"price": 0.79, "qty": 3}, "Eggs": {"price": 2.99, "qty": 1}}
        >>> print(summary(cart, discount=0.10))
         Receipt
        ------------------------------
        Bananas          x3  @ $  0.79  =  $   2.37
        Eggs             x1  @ $  2.99  =  $   2.99
        ------------------------------
        Subtotal:           $   5.36
        Discount (10%): -$   0.54
        TOTAL:              $   4.82
    """
    lines = [" Receipt", "-" * 30]
    if not cart:
        lines.append("Cart is empty.")
        return "\n".join(lines)
    for name, data in sorted(cart.items()):
        price = float(data["price"])
        qty = int(data["qty"])
        line_total = price * qty
        lines.append(f"{name:<16} x{qty:<2} @ ${price:>6.2f}  =  ${line_total:>7.2f}")
    subtotal = sum(float(v["price"]) * int(v["qty"]) for v in cart.values())
    total = calculate_total(cart, discount=discount)
    lines.append("-" * 30)
    lines.append(f"Subtotal:           ${subtotal:>7.2f}")
    if discount:
        lines.append(f"Discount ({discount:.0%}): -${subtotal*discount:>7.2f}")
    lines.append(f"TOTAL:              ${total:>7.2f}")
    return "\n".join(lines)


if __name__ == "__main__":
    # Demo usage (only runs if file executed directly)
    cart: Cart = {}
    add_item(cart, "bananas", 0.79, 3)
    add_item(cart, "almond milk", 3.49, 1)
    add_item(cart, "eggs", 2.99, 2)
    remove_item(cart, "eggs", 1)

    print()
    print(summary(cart, discount=0.15))  # 15% off example
