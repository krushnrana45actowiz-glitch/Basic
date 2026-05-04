import time
from datetime import datetime,timedelta,date
from dateutil.relativedelta import relativedelta
from zoneinfo import ZoneInfo

print(datetime.now())

print(datetime.today())

d=date(2026, 3, 30) #create specific date
print(d)

now=datetime.now()
today=datetime.today()

print(now.strftime("%d-%m-%Y %H:%M:%S"))

print(now.strftime("%H:%M:%S"))

print(now.strftime("%Y"))

print(now.strftime("%d/%m/%Y"))    #29/04/26

print(now.strftime("%d/%m/%y"))   #29/04/2026

print(now.strftime("%A, %B %d, %Y"))

#Add Days
new_date=today+ timedelta(days=5)
print("todays: ",today)
print("After 5 days: ",new_date)

#Add Months

new_dt=today + relativedelta(months=3)
print("Todays: ",today)
print("After 3 months",new_dt)

#Difference between timezone

first_time=input("Enter First time Zone: ")
second_time=input("Enter Second time Zone: ")

ftz=datetime.now(ZoneInfo(first_time))
stz=datetime.now(ZoneInfo(second_time))

print(ftz.utcoffset()-stz.utcoffset())