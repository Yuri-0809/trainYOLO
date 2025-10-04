## 看現在的電腦配置

import sys
import torch
import ultralytics
from ultralytics import YOLO

print("Python版本: ", sys.version)
print("PyTorch版本: ", torch.__version__)
print("是否支援CUDA: ", torch.cuda.is_available())
print("CUDA版本: ", torch.version.cuda)
print("cuDNN版本: ", torch.backends.cudnn.version())
if torch.cuda.is_available():
	print("GPU名稱", torch.cuda.get_device_name(0))
	print("GPU詳細屬性", torch.cuda.get_device_properties (0))
print("Ultralytics版本", ultralytics.__version__)
model = YOLO('yolov9c.pt')
model.info()
