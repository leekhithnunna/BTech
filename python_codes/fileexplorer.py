import os
for dirpath, dirname, filenames in os.walk('C:/Users/leekh/Dropbox'):
    print('Current path: ', dirpath)
    print('Directories: ', dirname)
    print('files', filenames)
