def refund(subtotal, damaged):
    if damaged:
        return subtotal
    fee = round(subtotal / 10)
    return subtotal - fee
