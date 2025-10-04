## .xml轉YOLO標記檔

import os
import xml.etree.ElementTree as ET

# 這裡放 VOC XML 的資料夾
xml_folder = r"C:\Users\User\Desktop\vedio_pic\labels_xml"
# YOLO 輸出的資料夾
output_folder = r"C:\Users\User\Desktop\vedio_pic\labels"

# 定義 classes
classes = ["pingpongball", "people"]

os.makedirs(output_folder, exist_ok=True)

def convert_bbox(size, box):
    dw = 1.0 / size[0]
    dh = 1.0 / size[1]
    xmin, xmax, ymin, ymax = box
    x = (xmin + xmax) / 2.0
    y = (ymin + ymax) / 2.0
    w = xmax - xmin
    h = ymax - ymin
    x = x * dw
    w = w * dw
    y = y * dh
    h = h * dh
    return (x, y, w, h)

for xml_file in os.listdir(xml_folder):
    if not xml_file.endswith(".xml"):
        continue

    in_file = open(os.path.join(xml_folder, xml_file))
    tree = ET.parse(in_file)
    root = tree.getroot()

    size = root.find("size")
    w = int(size.find("width").text)
    h = int(size.find("height").text)

    txt_name = os.path.splitext(xml_file)[0] + ".txt"
    out_file = open(os.path.join(output_folder, txt_name), "w")

    for obj in root.iter("object"):
        cls = obj.find("name").text
        if cls not in classes:
            continue
        cls_id = classes.index(cls)
        xmlbox = obj.find("bndbox")
        b = (
            int(xmlbox.find("xmin").text),
            int(xmlbox.find("xmax").text),
            int(xmlbox.find("ymin").text),
            int(xmlbox.find("ymax").text),
        )
        bb = convert_bbox((w, h), b)
        out_file.write(f"{cls_id} {' '.join([str(round(a, 6)) for a in bb])}\n")

    out_file.close()
