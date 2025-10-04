## 用電腦鏡頭測試訓練結果

import cv2
import torch
from ultralytics import YOLO

# 1. 讀取訓練好的 YOLOv9 模型
model = YOLO("models/best.pt")

# 2. 啟動電腦鏡頭
cap = cv2.VideoCapture(0)  # 0 表示默認攝影機

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break  # 如果無法讀取影像則退出

    # 3. 進行目標偵測
    results = model(frame)  # 推論

    # 4. 在影像上繪製偵測結果
    for result in results:
        for box in result.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])  # 取得邊界框座標
            confidence = box.conf[0].item()  # 取得信心分數
            class_id = int(box.cls[0].item())  # 取得類別 ID

            # 繪製邊界框
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            label = f"Ping Pong Ball: {confidence:.2f}"
            cv2.putText(frame, label, (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

    # 5. 顯示結果
    cv2.imshow("YOLOv9 Ping Pong Ball Detection", frame)

    # 6. 按下 'q' 鍵離開
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# 釋放資源
cap.release()
cv2.destroyAllWindows()
