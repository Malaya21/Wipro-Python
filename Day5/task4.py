dict = {"X": 20, "Y": 10, "Z": 30}

def fun(dict):
    
    value = min(dict.values())

    for key in dict:
        if dict[key] == value:
            print(key)
   


fun(dict)


 