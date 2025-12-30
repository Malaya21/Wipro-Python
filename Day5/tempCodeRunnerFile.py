d = {"x": 20, "y": 8, "z": 50}
 
mx_key = min(d, key=d.get)
print(mx_key)