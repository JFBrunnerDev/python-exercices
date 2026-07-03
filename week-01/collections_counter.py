from collections import Counter

def collection_counter(rule):
    return Counter((x["category"]) for x in rule)


        
if __name__=="__main__":
    items = [
        {"name": "apple", "category": "fruit"},
        {"name": "carrot", "category": "vegetable"},
        {"name": "banana", "category": "fruit"},
        {"name": "broccoli", "category": "vegetable"},
        {"name": "cherry", "category": "fruit"},
        {"name": "leek", "category": "vegetable"},
    ]
    print(collection_counter(items))