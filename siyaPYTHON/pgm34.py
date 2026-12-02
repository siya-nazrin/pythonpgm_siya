age=int(input("Enter age: "))
elg=lambda age:"Eligible for voting" if age >= 18 else "Not eligible for voting"
print(elg(age))
