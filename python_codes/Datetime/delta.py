# This function calculates the future date by adding a specific number of days to the current date 
# and prints that future date.
import datetime

tday = datetime.date.today()
tdelta = datetime.timedelta(days = 7)

print(tday + tdelta)
print(tday - tdelta)
