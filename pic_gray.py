## 圖片轉灰階

import cv2
import os
import glob

def convert_to_grayscale(input_dir, output_dir):
    # 建立輸出資料夾
    os.makedirs(output_dir, exist_ok=True)

    # 讀取所有圖片檔案 (jpg、png 都可以)
    image_files = glob.glob(os.path.join(input_dir, "*.*"))

    for i, img_path in enumerate(image_files):
        # 讀取圖片
        img = cv2.imread(img_path)

        if img is None:
            print(f"⚠️ 無法讀取: {img_path}")
            continue

        # 轉換成灰階
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        # 輸出檔名
        filename = os.path.basename(img_path)
        save_path = os.path.join(output_dir, filename)

        # 儲存灰階圖片
        cv2.imwrite(save_path, gray)
        print(f"✅ 已轉換: {save_path}")

    print("全部完成！")

# 使用範例
input_dir = r"C:\Users\User\Desktop\vedio_pic\images"         # 放原始圖片的資料夾
output_dir = r"C:\Users\User\Desktop\vedio_pic\gray_image"   # 灰階輸出資料夾
convert_to_grayscale(input_dir, output_dir)
