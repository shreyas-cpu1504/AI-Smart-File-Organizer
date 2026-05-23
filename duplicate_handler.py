import os


def rename_duplicates(folder):
    seen = {}

    for file in os.listdir(folder):
        path = os.path.join(folder, file)

        if os.path.isfile(path):
            filename, extension = os.path.splitext(file)

            if file in seen:
                count = seen[file]
                new_name = f"{filename}_{count}{extension}"
                new_path = os.path.join(folder, new_name)

                os.rename(path, new_path)
                seen[file] += 1

            else:
                seen[file] = 1


rename_duplicates("Downloads")