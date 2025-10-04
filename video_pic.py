## 影片轉圖片

import cv2
import os

def extract_frames(video_path, output_dir, frame_interval=30):
    # 建立輸出資料夾
    os.makedirs(output_dir, exist_ok=True)

    # 讀取影片
    cap = cv2.VideoCapture(r"C:\Users\User\Videos\螢幕錄製內容\螢幕錄製 2025-10-03 224733.mp4")
    if not cap.isOpened():
        print("無法開啟影片！")
        return

    frame_count = 0
    saved_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break  # 讀到結尾

        # 每隔 frame_interval 幀儲存一張圖片
        if frame_count % frame_interval == 0:
            filename = os.path.join(output_dir, f"frame_{saved_count:05d}.jpg")
            cv2.imwrite(filename, frame)
            print(f"已儲存: {filename}")
            saved_count += 1

        frame_count += 1

    cap.release()
    print(f"完成，共輸出 {saved_count} 張圖片")

# 使用範例
video_path = "example.mp4"
output_dir = r"C:\Users\User\Desktop\vedio_pic"
extract_frames(video_path, output_dir, frame_interval=30)  # 每30幀存一次 (大約1秒)
