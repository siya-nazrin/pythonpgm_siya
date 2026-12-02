lst = list(map(int, input("enter list elements:").split()))

new_list = []

for x in lst:
    if x not in new_list:
        new_list.append(x)

print("list after removing duplicate:", new_list)
