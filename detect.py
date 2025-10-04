## 看結果

import ultralytics
ultralytics.checks()

from ultralytics import YOLO

model = YOLO('models/pps_gray_best2.pt')  # Step 1：載入已訓練的模型 best.pt

model.predict(
    source='image/test/images',  # 指定待偵測影像子目錄
    conf=0.1,               # 物件信心閾值
    iou=0.5,                # NMS（非極大值抑制）的 IOU 閾值
    imgsz=640,              # 圖像大小
    max_det=10,             # 每張圖片最多偵測到的物件數量
    line_width=2,           # 偵測框的線條寬度
    device = 0,             # 強制使用 GPU 訓練
    save=True,              # 儲存偵測結果影像
    save_txt=True,          # 儲存物件標註的文字檔（YOLO 格式）
    save_conf=True,         # 儲存標註的信心值
    save_crop=True,         # 儲存裁切後的物件影像
    visualize=False         # 是否啟用動畫視覺化
)
