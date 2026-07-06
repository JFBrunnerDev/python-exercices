def name_sorting(rule):
    return sorted(rule, key=lambda x: (x["dept"], -x["salary"]))



if __name__=="__main__":
    employees = [
    {"name": "Alice", "dept": "IT", "salary": 4500},
    {"name": "Bob", "dept": "RH", "salary": 3800},
    {"name": "Chloe", "dept": "IT", "salary": 5200},
    {"name": "David", "dept": "Finance", "salary": 4900},
    {"name": "Emma", "dept": "RH", "salary": 4100},
    {"name": "Farid", "dept": "IT", "salary": 4700},
    {"name": "Gabrielle", "dept": "Finance", "salary": 5300},
]
    print(name_sorting(employees))