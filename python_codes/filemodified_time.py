import os
from datetime import datetime
os.chdir('C:/Users/leekh/Dropbox')

mac_time = os.stat('Leekhith Nunna.txt').st_mtime
print(datetime.fromtimestamp(mac_time))
