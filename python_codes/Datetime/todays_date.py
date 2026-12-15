import datetime
import sys

d = int(input("Enter 1 for today's date, or press any number to exit: "))
if d == 1:
    today = datetime.date.today()
    print("Today's date is:", today)
else:
    sys.exit("Thank you!")
