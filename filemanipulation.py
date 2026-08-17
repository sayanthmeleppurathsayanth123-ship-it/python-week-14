import os

folder = "projects\\image"
allowed_extensions = (".txt", ".jpeg")

index = 1

for filename in os.listdir(folder):
    old_path = os.path.join(folder, filename)

    if os.path.isfile(old_path) and filename.lower().endswith(allowed_extensions):
        name, ext = os.path.splitext(filename)
        new_name = f"files{index}{ext}"
        new_path = os.path.join(folder, new_name)
        os.rename(old_path, new_path)
        index += 1

print("Renaming the all files")