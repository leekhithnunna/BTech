import datetime
import pytz

# Get the current datetime in UTC
dt_utcnow = datetime.datetime.now(tz=pytz.UTC)

# Convert UTC datetime to Mountain timezone
dt_mtn = dt_utcnow.astimezone(pytz.timezone('US/Mountain'))
print("Mountain timezone:", dt_mtn)

# Get the current local time and localize it to Mountain timezone
dt_mtn = datetime.datetime.now()
mtn_tz = pytz.timezone('US/Mountain')
dt_mtn = mtn_tz.localize(dt_mtn)
print("Localized Mountain timezone:", dt_mtn)

# Convert Mountain timezone datetime to Eastern timezone
dt_east = dt_mtn.astimezone(pytz.timezone('US/Eastern'))
print("Eastern timezone:", dt_east)
