lst = list(map(int, input("enter list elements:").split()))

unique = list(set(lst))
unique.sort()

if len(unique) >= 2:
    print("second largest element is:", unique[-2])
else:
    print("second largest element does not exist")
