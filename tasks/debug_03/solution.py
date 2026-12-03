def get_price(catalog, sku):
    return catalog["price"].get(sku)
