import datetime

date_str = input("Enter your birthday date (YYYY-MM-DD): ")
year, month, day = map(int, date_str.split('-'))

d = datetime.date(year, month, day)

print(d)
