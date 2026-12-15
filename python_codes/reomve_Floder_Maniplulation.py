import os
import shutil
import stat

# Path to the main folder
main_folder_path = "processed"

# Function to force remove read-only files
def handle_remove_readonly(func, path, _):
    os.chmod(path, stat.S_IWRITE)
    func(path)

# Move files to main folder
for root, dirs, files in os.walk(main_folder_path, topdown=False):
    for file_name in files:
        file_path = os.path.join(root, file_name)
        if root != main_folder_path:
            destination_path = os.path.join(main_folder_path, file_name)
            count = 1
            while os.path.exists(destination_path):
                base, ext = os.path.splitext(file_name)
                destination_path = os.path.join(main_folder_path, f"{base}_{count}{ext}")
                count += 1
            shutil.move(file_path, destination_path)

# Now remove all subdirectories (forcefully)
for root, dirs, _ in os.walk(main_folder_path, topdown=False):
    for dir_name in dirs:
        dir_path = os.path.join(root, dir_name)
        shutil.rmtree(dir_path, onerror=handle_remove_readonly)

print("✅ Done: All files moved and subfolders deleted (with permissions handled).")
