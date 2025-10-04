## 訓練
## 要在終端機(Terminal)裝的套件
# pip uninstall pip setuptools
# pip3 install --upgrade pip
# pip3 install --upgrade setuptools
# pip3 install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
# pip3 install ultralytics

import ultralytics
from ultralytics import YOLO  # YOLOv 套件
import multiprocessing         # 多執行緒相關套件

if __name__ == '__main__':
    multiprocessing.freeze_support()  # 避免多執行緒錯誤（在 Windows 上需要）

    model = YOLO('models/yolov10s.pt')  # Step 1：載入預訓練模型 (我使用yolov10s.pt)
    # 第一次用直接打入 'models/yolov10s.pt' 就行，會自動下載

    results = model.train(
        data="yaml/pingpong.yaml",  # 訓練數據集配置檔
        imgsz=640,    # 訓練影像大小
        epochs=100,   # 訓練週期數
        patience=30,  # 提前停止條件，無改進超過 30 輪就停止
        batch=8,      # 訓練批次大小
        project="yolov10s_pps_gray_02", # 訓練專案名稱

        name="pps_gray_02",  # 訓練結果存檔名稱
        degrees = 10,        # 旋轉角度範圍 (隨機旋轉影像)，"10" 是指最多 ±10°
        shear = 5,           # 讓圖片往某個方向傾斜，"5" 是指最多 ±5°
        translate = 0.1,     # 平移比例(模擬相機位置不固定的情況)
        scale = 0.25,        # 縮放比例
        fliplr = 0.5,        # 水平翻轉機率
        mosaic = 1           # 把 4 張圖片拼接成 1 張，再隨機縮放、拼接
                                # 讓模型一次看到更多物件、不同背景
                                # 提升小物件的學習效果
    )