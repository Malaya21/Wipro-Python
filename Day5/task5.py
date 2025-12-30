data = {"C": 30, "A": 10, "B": 20}

def fun(data):
    lst = list(data.values())
    lst.sort()
    length = len(lst)

    if length % 2 == 0:
        mid = length // 2
        median = (lst[mid - 1] + lst[mid]) / 2
        print("Median is:", median)
    else:
        print("Median is:", lst[length // 2])

fun(data)
