class bank:
 def __init__(self,accno,name,acctype,balance):
   self.accno=accno
   self.name=name
   self.acctype=acctype
   self.balance=balance
   
   
 def deposit(self,amount):
   self.balance=self.balance+amount
   print("amuont deposited successfully")
   
 def withdraw(self,amount):
   if amount<=self.balance:
      self.balance=self.balance-amount
      print("amount withdrawed successfully")
   else:
      print("insufficient balance")
      
 def display(self):
   print("account number:",self.accno)
   print("name:",self.name)
   print("account type:",self.acctype)
   print("balance:",self.balance)
   
b1=bank(101,"varsha","savings",5000)
b1.display()
b1.deposit(2000)
print("balance after deposit :",b1.balance)
b1.withdraw(1000)
print("balance after withdrawal:",b1.balance)


      
      
   
