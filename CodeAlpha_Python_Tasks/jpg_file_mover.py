# Task 3: Task Automation - Move all .jpg files to a new folder

import os
import shutil

def setup_demo_folder(folder_name):
    if not os.path.exists(folder_name):
        os.makedirs(folder_name)
        sample_files = ["vacation1.jpg", "profile_pic.jpg", "notes.txt", "banner.jpg", "report.pdf"]
        for fname in sample_files:
            with open(os.path.join(folder_name, fname), "w") as f:
                f.write("sample content")
        print(f"Created demo folder '{folder_name}' with sample files for testing.\n")

source_folder = input("Enter source folder name (press Enter for 'sample_downloads'): ").strip()
if not source_folder:
    source_folder = "sample_downloads"
    setup_demo_folder(source_folder)

destination_folder = os.path.join(source_folder, "JPG_Images")

if not os.path.exists(source_folder):
    print("Source folder does not exist. Please check the path.")
else:
    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)
        
    moved_count = 0
    for filename in os.listdir(source_folder):
        file_path = os.path.join(source_folder, filename)
        if os.path.isfile(file_path) and filename.lower().endswith(".jpg"):
            shutil.move(file_path, os.path.join(destination_folder, filename))
            print(f"Moved: {filename} -> {destination_folder}")
            moved_count += 1
            
    print(f"\nDone! Moved {moved_count} .jpg file(s) to '{destination_folder}'.")
