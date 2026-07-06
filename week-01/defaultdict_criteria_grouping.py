from collections import defaultdict

def criteria_grouping(rule):
    d = defaultdict(list)
    for x in rule:
        d[x["dept"]].append(x["salary"])

    result={dept:sum(salary)/len(salary) for dept, salary in d.items()}

    return max(result.items(), key=lambda x: x[1])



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
    print(criteria_grouping(employees))
