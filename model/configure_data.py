import os
import shutil
import pandas as pd

metadata_path = "data_raw/HAM10000_metadata.csv"

image_dirs = ["data_raw/HAM10000_images_part_1", "data_raw/HAM10000_images_part_2"]

output_dir = "data"

benign_dir = os.path.join(output_dir, "benign")
malignant_dir = os.path.join(output_dir, "malignant")

os.makedirs(benign_dir, exist_ok=True)
os.makedirs(malignant_dir, exist_ok=True)

df = pd.read_csv(metadata_path)

malignant_labels = ["mel", "bcc"]

for _, row in df.iterrows():
    image_id = row["image_id"]
    dx = row["dx"]

    image_name = image_id + ".jpg"

    src_path = None

    for folder in image_dirs:
        temp_path = os.path.join(folder, image_name)

        if os.path.exists(temp_path):
            src_path = temp_path
            break

    if src_path is None:
        continue

    if dx in malignant_labels:
        dst_path = os.path.join(malignant_dir, image_name)
    else:
        dst_path = os.path.join(benign_dir, image_name)

    shutil.copyfile(src_path, dst_path)

print("Dataset organised successfully!")
