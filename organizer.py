import os
import shutil
from pathlib import Path
target_folder = Path(r"C:\Users\NAZREEN\OneDrive\Desktop\file_organizer")  
file_types = {
    "Images": [".png", ".jpg", ".jpeg", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Compressed": [".zip", ".rar"],
}
for file in target_folder.iterdir():
    if file.is_file():
        file_ext = file.suffix.lower()
        for category, extensions in file_types.items():
            if file_ext in extensions:
                category_folder = target_folder / category
                category_folder.mkdir(exist_ok=True)
                shutil.move(str(file), str(category_folder / file.name))

                print(f"Moved: {file.name} → {category}")
                break
