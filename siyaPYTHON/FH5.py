import csv
data = [
    {"name": "Anu", "age": 20},
    {"name": "Basil", "age": 21}
]
with open("out.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "age"])

    writer.writeheader()
    writer.writerows(data)

with open("out.csv", "r", newline="") as f:
    for row in csv.reader(f):
        print(row)
