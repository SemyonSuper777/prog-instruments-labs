"""Original tangled implementation kept for before/after comparison."""


def total_order(lines, customer_type, discount, shipping_region):
    total = 0
    for line in lines:
        if line["quantity"] < 0:
            raise ValueError("Invalid quantity")
        if line["price"] < 0:
            raise ValueError("Invalid price")
        total = total + line["quantity"] * line["price"]
    if customer_type == "vip":
        total = total * 0.9
    elif customer_type == "employee":
        total = total * 0.8
    if discount > 0:
        total = total - discount
    if total < 0:
        total = 0
    if shipping_region == "local":
        total = total + 5
    elif shipping_region == "national":
        total = total + 15
    elif shipping_region == "international":
        total = total + 40
    else:
        raise ValueError("Unknown shipping region")
    return round(total, 2)
