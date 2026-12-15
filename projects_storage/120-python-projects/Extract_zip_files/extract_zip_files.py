import os
import zipfile
import sys
import argparse

# Code to add CLI
parser = argparse.ArgumentParser()
parser.add_argument("-l", "--zippedfile", required=True, help="Path to the zipped file (e.g., 'C:\\Users\\leekh\\Dropbox\\Mesa.zip')")
args = vars(parser.parse_args())

# Catching the user-defined zip file
zip_file = args['zippedfile']

# To check if the entered zip file is present in the directory
if not os.path.exists(zip_file):
    sys.exit(f"No such file present in the directory: {zip_file}")

# Function to extract the zip file
def extract(zip_file):
    file_name = os.path.splitext(os.path.basename(zip_file))[0]  # Extract file name without extension
    if zip_file.endswith(".zip"):
        # Will use this to save the unzipped file in the current directory
        current_working_directory = os.getcwd()
        new_directory = os.path.join(current_working_directory, file_name)
        # Logic to unzip the file
        with zipfile.ZipFile(zip_file, 'r') as zip_object:
            zip_object.extractall(new_directory)
        print(f"Extracted successfully into '{new_directory}'!")
    else:
        print(f"'{zip_file}' is not a zip file")

# Extract the specified zip file
extract(zip_file)
