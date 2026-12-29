import os
import shutil

base_path = os.path.dirname(os.path.abspath(__file__))

source_folder = base_path
destination_folder = os.path.join(base_path, "Images")

files = os.listdir(source_folder)

count = 0

if not os.path.exists(destination_folder):
    os.mkdir(destination_folder)
    print("Images folder created successfully")
else:
    print("Images folder already exists")

for filename in files:
    if filename.lower().endswith(".jpg"):
        source_path = os.path.join(source_folder, filename)
        shutil.move(source_path, destination_folder)
        count += 1
        print(filename, "moved successfully")
    else:
        print(filename, "is not a JPG file")

print("File organization completed!")
print("Total files moved:", count)

    