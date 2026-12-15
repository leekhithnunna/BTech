import datetime
import pytz

# Create a datetime object with a specific timezone (UTC)
dt = datetime.datetime(2016, 7, 24, 12, 30, 45, tzinfo=pytz.UTC)
print("Datetime with timezone (UTC):", dt)
