lines = []
with open("sample.txt", "r") as f:
    for line in f:
        lines.append(line.rstrip("\n"))

print(lines)
