import os
import shutil
from pathlib import Path

DOWNLOADS = Path.home() / "Downloads"

FILE_TYPES = {
    "Images": [".png", ".jpg", ".jpeg", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv"],
    "Code": [".py", ".java", ".c"]
}


def organize_files(folder_path):
    folder_path = Path(folder_path)

    if not folder_path.exists() or not folder_path.is_dir():
        raise FileNotFoundError(f"Folder not found: {folder_path}")

    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):
            extension = Path(file).suffix.lower()

            moved = False

            for category, extensions in FILE_TYPES.items():
                if extension in extensions:
                    category_folder = os.path.join(folder_path, category)
                    os.makedirs(category_folder, exist_ok=True)

                    shutil.move(file_path, os.path.join(category_folder, file))
                    print(f"Moved {file} -> {category}")
                    moved = True
                    break

            if not moved:
                others = os.path.join(folder_path, "Others")
                os.makedirs(others, exist_ok=True)
                shutil.move(file_path, os.path.join(others, file))
                print(f"Moved {file} -> Others")


if __name__ == "__main__":
    organize_files(DOWNLOADS)