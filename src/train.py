from ultralytics import YOLO
import torch
import os
from pathlib import Path

# Fix PyTorch security
torch.serialization.add_safe_globals([torch.nn.modules.container.Sequential])

def train_model():
    # FULL PATHS - No confusion
    data_yaml = str(Path('datasets/data.yaml').resolve())
    print(f"📁 Dataset: {data_yaml}")
    
    model = YOLO('yolov8n.pt')
    
    model.train(
        data=data_yaml,
        epochs=100, 
        imgsz=640, 
        device='cpu',
        batch=8,
        project='runs/detect',
        name='doc_detection_v1',
        patience=20,
        cache=False  # Disable cache issues
    )

if __name__ == '__main__':
    train_model()
