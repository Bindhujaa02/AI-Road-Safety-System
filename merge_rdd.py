from pathlib import Path
import shutil

RDD = Path(r"C:\Users\admin\Desktop\RDD_India")
DEST = Path(r"C:\Users\admin\Desktop\AI_Road_Safety\dataset\Pothole.v1-raw.yolov8")

# RDD class → our class
CLASS_MAP = {
    0: 1,  # D00 → road_damage
    1: 1,  # D20 → road_damage
    2: 0,  # D40 → pothole
    3: 1   # D44 → road_damage
}

for split in ["train", "valid", "test"]:

    src_images = RDD / split / "images"
    src_labels = RDD / split / "labels"

    dst_images = DEST / split / "images"
    dst_labels = DEST / split / "labels"

    dst_images.mkdir(parents=True, exist_ok=True)
    dst_labels.mkdir(parents=True, exist_ok=True)

    count = 0

    for label_file in src_labels.glob("*.txt"):

        image_name = label_file.stem

        # Find image
        image_file = None
        for ext in [".jpg", ".jpeg", ".png", ".JPG", ".JPEG", ".PNG"]:
            candidate = src_images / (image_name + ext)
            if candidate.exists():
                image_file = candidate
                break

        if image_file is None:
            continue

        # Make unique filename to avoid overwriting existing pothole images
        new_name = f"rdd_{image_file.name}"
        new_label = f"rdd_{label_file.name}"

        # Convert labels
        new_lines = []

        with open(label_file, "r") as f:
            for line in f:
                parts = line.strip().split()

                if len(parts) != 5:
                    continue

                old_class = int(parts[0])

                if old_class in CLASS_MAP:
                    parts[0] = str(CLASS_MAP[old_class])
                    new_lines.append(" ".join(parts))

        if not new_lines:
            continue

        # Copy image
        shutil.copy2(image_file, dst_images / new_name)

        # Save converted label
        with open(dst_labels / new_label, "w") as f:
            f.write("\n".join(new_lines) + "\n")

        count += 1

    print(f"{split}: added {count} images")


print("\nRDD MERGE COMPLETE!")