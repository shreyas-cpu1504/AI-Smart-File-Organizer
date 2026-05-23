import os
import pandas as pd
import matplotlib.pyplot as plt


def analyze_folder(folder):
    data = {}

    for file in os.listdir(folder):
        path = os.path.join(folder, file)

        if os.path.isfile(path):
            extension = os.path.splitext(file)[1]

            data[extension] = data.get(extension, 0) + 1

    df = pd.DataFrame(data.items(), columns=["Extension", "Count"])

    print(df)

    plt.figure(figsize=(8, 5))
    plt.bar(df["Extension"], df["Count"])
    plt.xlabel("File Type")
    plt.ylabel("Count")
    plt.title("File Type Distribution")
    plt.show()


analyze_folder("Downloads")