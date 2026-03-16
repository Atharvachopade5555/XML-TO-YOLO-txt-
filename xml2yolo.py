import xml.etree.ElementTree as ET
import os

# Folder containing XML files
xml_folder = "dataset/annotations "

# Folder where YOLO labels will be saved
output_folder = "datasets/labels"

# Classes in your dataset
classes = ["box", "cardboard", "carton"]

# Create labels folder if not exists
os.makedirs(output_folder, exist_ok=True)

# Loop through XML files
for xml_file in os.listdir(xml_folder):

    if not xml_file.endswith(".xml"):
        continue

    xml_path = os.path.join(xml_folder, xml_file)

    tree = ET.parse(xml_path)
    root = tree.getroot()

    size = root.find("size")

    if size is None:
        print(f"Skipping {xml_file} (missing size tag)")
        continue

    img_w = int(size.find("width").text)
    img_h = int(size.find("height").text)

    txt_filename = xml_file.replace(".xml", ".txt")
    txt_path = os.path.join(output_folder, txt_filename)

    with open(txt_path, "w") as f:

        for obj in root.findall("object"):

            cls = obj.find("name").text

            if cls not in classes:
                continue

            cls_id = classes.index(cls)

            xmlbox = obj.find("bndbox")

            xmin = float(xmlbox.find("xmin").text)
            ymin = float(xmlbox.find("ymin").text)
            xmax = float(xmlbox.find("xmax").text)
            ymax = float(xmlbox.find("ymax").text)

            # Convert to YOLO format
            x_center = ((xmin + xmax) / 2) / img_w
            y_center = ((ymin + ymax) / 2) / img_h
            width = (xmax - xmin) / img_w
            height = (ymax - ymin) / img_h

            f.write(f"{cls_id} {x_center:.6f} {y_center:.6f} {width:.6f} {height:.6f}\n")

print("✅ XML to YOLO conversion completed!")
