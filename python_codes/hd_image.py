import os
from PIL import Image

def convert_images_to_hd(input_folder, dpi=(600, 600)):
    # Create the 'HD' folder inside the input folder
    hd_folder = os.path.join(input_folder, "HD")
    os.makedirs(hd_folder, exist_ok=True)

    # Supported image extensions
    image_extensions = (".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".webp")

    for filename in os.listdir(input_folder):
        if filename.lower().endswith(image_extensions):
            input_path = os.path.join(input_folder, filename)
            output_path = os.path.join(hd_folder, filename)

            try:
                with Image.open(input_path) as img:
                    img.save(output_path, dpi=dpi)
                    print(f"[✓] Converted: {filename} → HD/{filename}")
            except Exception as e:
                print(f"[✗] Failed to process {filename}: {e}")

# Example usage:
input_folder = "images"  # 🔁 Replace with your folder path
convert_images_to_hd(input_folder)
