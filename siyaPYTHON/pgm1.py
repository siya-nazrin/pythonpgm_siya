startyear=int(input("enter the start year:"))
endyear=int(input("enter the end year:"))
print("list of leap years:")
#loop through between the start and end year
for year in range(startyear,endyear):
   #check if the year is a leapyear
   if((year%4==0)and(year%100!=0))or(year%400==0):
     print(year)
