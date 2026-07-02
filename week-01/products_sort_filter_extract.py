def price_sorting_rev(rule):
    result=sorted(rule, key=lambda x: x["price"], reverse=True)

    return result

if __name__=="__main__":
    products = [
        {"name": "keyboard", "price": 45, "stock": 12},
        {"name": "mouse", "price": 20, "stock": 0},
        {"name": "screen", "price": 150, "stock": 5},
        {"name": "headset", "price": 60, "stock": 8},
    ]
    
    price_sorting = price_sorting_rev(products)

    name_only=[x["name"] for x in price_sorting]

    in_stock_sorted = [x["name"] for x in sorted([x for x in products if x["stock"]>0], key=lambda x: x["stock"])]

    print(price_sorting)
    print(name_only)
    print(in_stock_sorted)
