from PIL import Image
import os

photos_dir = "photos"
files = os.listdir(photos_dir)

for file in files:
    if file.endswith(".jpg") or file.endswith(".png") or file.endswith(".webp"):
        filepath = os.path.join(photos_dir, file)
        try:
            img = Image.open(filepath)
            img = img.convert("RGB")
            # Resize to good size for D-ID
            img = img.resize((512, 512))
            # Save as proper JPG
            new_filepath = os.path.join(photos_dir, file.replace(".png", ".jpg").replace(".webp", ".jpg"))
            img.save(new_filepath, "JPEG", quality=95)
            print(f"Fixed: {file}")
        except Exception as e:
            print(f"Error fixing {file}: {str(e)}")

print("All photos fixed!")

