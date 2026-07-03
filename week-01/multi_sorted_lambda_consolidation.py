def multi_sorted_lambda(rule):
    return sorted(rule, key=lambda x: (-x["grade"], x["age"]))

if __name__=="__main__":
    students = [
    {"name": "Lea", "grade": 14, "age": 20},
    {"name": "Marc", "grade": 16, "age": 22},
    {"name": "Nina", "grade": 14, "age": 19},
    {"name": "Theo", "grade": 16, "age": 21},
]
    print(multi_sorted_lambda(students))