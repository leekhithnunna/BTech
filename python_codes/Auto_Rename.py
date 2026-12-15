import os

# Use raw string or double backslashes to avoid escape character issues
os.chdir(r'C:\Users\leekh\OneDrive\Music')

for f in os.listdir():
    # Skip directories, only process files
    if os.path.isfile(f):
        file_name, file_ext = os.path.splitext(f)
        
        try:
            f_title, f_course, f_number = file_name.split('-')
            f_title = f_title.strip()
            f_course = f_course.strip()
            f_number = f_number.strip()[1:].zfill(2)
            
            # Construct the new name correctly
            new_name = '{}-{}-{}{}'.format(f_title, f_course, f_number, file_ext)
            
            # Rename the file
            os.rename(f, new_name)
            print(f'Renamed: {f} to {new_name}')
        except ValueError:
            # Skip files that do not match the expected format
            print(f'Skipping file with unexpected format: {f}')
