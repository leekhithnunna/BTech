import os
import time
from PIL import Image
import imagehash

def remove_low_quality_images(image_folder, quality_threshold=(800, 800), retries=3):
    for filename in os.listdir(image_folder):
        if filename.endswith(('jpg', 'jpeg', 'png')):
            img_path = os.path.join(image_folder, filename)
            with Image.open(img_path) as img:
                width, height = img.size
 
                if width < quality_threshold[0] or height < quality_threshold[1]:
                    print(f'Removing low-quality image: {filename}')
                    attempt = 0
                    while attempt < retries:
                        try:
                            os.remove(img_path)
                            print(f'Successfully removed: {filename}')
                            break  # Exit the loop if successful
                        except PermissionError:
                            print(f'Permission denied for {filename}. Retrying...')
                            time.sleep(1)  # Wait 1 second before retrying
                            attempt += 1
                    else:
                        print(f'Failed to remove {filename} after {retries} attempts.')

def find_duplicates(image_folder):
    hashes = {}
    duplicates = []
    
    for filename in os.listdir(image_folder):
        if filename.endswith(('jpg', 'jpeg', 'png')):
            img_path = os.path.join(image_folder, filename)
            with Image.open(img_path) as img:
                hash_value = imagehash.average_hash(img)
                
                if hash_value in hashes:
                    print(f'Duplicate found: {filename} is similar to {hashes[hash_value]}')
                    duplicates.append(img_path)
                else:
                    hashes[hash_value] = filename
                
    return duplicates

def main(image_folder):
    if not os.path.exists(image_folder):
        print(f"Error: The specified folder does not exist: {image_folder}")
        return  

    
    remove_low_quality_images(image_folder, quality_threshold=(800, 800))  # Adjust quality as needed

    duplicates = find_duplicates(image_folder)

    for duplicate in duplicates:
        print(f'Removing duplicate image: {duplicate}')
        try:
            os.remove(duplicate)
            print(f'Successfully removed duplicate: {duplicate}')
        except PermissionError:
            print(f'Permission denied for {duplicate}. Unable to remove.')

if __name__ == '_main_':
    folder_path = r'C:\Users\leekh\Downloads\CODING\AI_Algorithms\project\Gallary'  # Update this path
    main(folder_path)
