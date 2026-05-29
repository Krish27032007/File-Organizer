import os
import shutil
from collections import defaultdict

# Define file categories
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx", ".xlsx"],
    "Music": [".mp3", ".wav", ".flac"],
    "Archives": [".zip", ".rar", ".7z", ".tar"],
    "Programs": [".exe", ".py", ".cpp", ".java"],
}

def get_category(extension):
    """Return category name for a given file extension."""
    for category, extensions in FILE_TYPES.items():
        if extension.lower() in extensions:
            return category
    return "Others"

def organize_files(folder_path):
    
    if not os.path.exists(folder_path):
        print(" Folder not found!")
        return

    files_moved = defaultdict(int)

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        if os.path.isfile(file_path):
            ext = os.path.splitext(filename)[1]
            category = get_category(ext)

            category_folder = os.path.join(folder_path, category)
            os.makedirs(category_folder, exist_ok=True)

            shutil.move(file_path, os.path.join(category_folder, filename))
            files_moved[category] += 1

    # Display summary
    print("\n✅ Files Organized Successfully!")
    print("----------------------------------")
    total = 0
    for cat, count in files_moved.items():
        print(f"{cat}: {count} files")
        total += count
    print("----------------------------------")
    print(f"Total files organized: {total}")

# Main code
if __name__ == "__main__":
    path = input("Enter folder path to organize: ").strip()
    organize_files(path)
