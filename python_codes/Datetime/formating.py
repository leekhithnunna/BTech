import datetime
import pytz

# Get the current local time and localize it to Mountain timezone
dt_mtn = datetime.datetime.now()
mtn_tz = pytz.timezone('US/Mountain')
dt_mtn = mtn_tz.localize(dt_mtn)

# Print the Mountain timezone datetime in a formatted string
print("Formatted Mountain timezone date:", dt_mtn.strftime('%B %d, %Y'))

# Convert a date string to a datetime object
dt_str = 'July 24, 2016'
dt = datetime.datetime.strptime(dt_str, '%B %d, %Y')
print("Converted datetime object from string:", dt)

# Notes:
# strftime - Datetime to String
# strptime - String to Datetime
