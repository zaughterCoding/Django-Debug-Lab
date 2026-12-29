def receive(item, count):
    item.stock += count
    item.save(update_fields=["price"])
    return item.stock
