data = {"C": 3, "B": 2, "A": 1}

def Sorting(data):
    sort = dict(sorted(data.items()))
    print(sort)
    values = sorted(data.values(), reverse=True)
    result = {}

    for v in values:
     for k in data:
        if data[k] == v and k not in result:
            result[k] = v
    print(result)
 
Sorting(data)
