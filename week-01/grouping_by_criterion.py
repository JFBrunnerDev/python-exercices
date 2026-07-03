def clean_loop(rule):
    clean = {}
    for x in rule:
        category = x["category"]
        if category not in clean:
            clean[category] = []
        clean[category].append(x["name"])
    return clean

if __name__=="__main__":
    items = [
        {"name": "apple", "category": "fruit"},
        {"name": "carrot", "category": "vegetable"},
        {"name": "banana", "category": "fruit"},
        {"name": "broccoli", "category": "vegetable"},
        {"name": "cherry", "category": "fruit"},
    ]
    print(clean_loop(items))