import csv

with open("Marksheet.csv", "r") as file:
    reader = csv.reader(file)
    next(reader) # Skip header row
    for row in reader:
        print(row)
