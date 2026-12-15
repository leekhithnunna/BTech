import datetime
import pytz

# Get the current datetime in UTC
dt_utcnow = datetime.datetime.now(tz=pytz.UTC)
print("Current UTC time using now():", dt_utcnow)

# Get the current datetime in UTC (alternative method)
dt_utcnow2 = datetime.datetime.utcnow().replace(tzinfo=pytz.UTC)
print("Current UTC time using utcnow():", dt_utcnow2)
