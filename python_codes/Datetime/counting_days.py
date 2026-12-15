import datetime

tday = datetime.date.today()
bday = datetime.date(2024, 9, 12)

till = bday - tday
print(till)
print(till.total_seconds())
