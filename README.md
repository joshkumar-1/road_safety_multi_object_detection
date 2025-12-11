# Road Safety Multi-Object Detection (Cars + People)

Real-time multi-class road-scene perception system optimized for edge deployment.
Detects vehicles and pedestrians (cars, trucks, buses, people, bicycles) using YOLOv8,
exports to ONNX/TensorRT for low-latency inference, and provides a simple demo and ROS2 integration scaffold.

## Features
- Train YOLOv8 on COCO/BDD100K or a custom dataset
- Real-time inference script (OpenCV)
- ONNX export and TensorRT optimization placeholders
- Simple zone/alert example (danger zone overlay)
- README contains step-by-step instructions to push to GitHub

## Repo structure
```
road_safety_multi_object_detection/
├── README.md
├── requirements.txt
├── LICENSE
├── data/
│   ├── sample_images/  # add your images here
│   └── datasets.yaml
├── models/
│   └── (place exported models here)
├── src/
│   ├── train.py
│   ├── infer.py
│   ├── export_onnx.py
│   ├── utils.py
│   └── zone.py
├── docker/
│   └── Dockerfile
└── demo/
    └── demo_instructions.md
```

## Quickstart (local)
1. Install dependencies (prefer a virtualenv):
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
2. Prepare dataset:
   - Use COCO / BDD100K or collect images and label in YOLO format.
   - Edit `data/datasets.yaml` to point to train/val folders.
3. Train (example uses ultralytics YOLOv8):
   ```bash
   python src/train.py --data data/datasets.yaml --epochs 30 --imgsz 640 --batch 16
   ```
4. Run inference:
   ```bash
   python src/infer.py --weights runs/detect/train/weights/best.pt --source 0
   ```
5. Export to ONNX:
   ```bash
   python src/export_onnx.py --weights runs/detect/train/weights/best.pt --output models/worker_detector.onnx
   ```

## Pushing to GitHub (from your machine)
1. Initialize local git repo (if not already):
   ```bash
   cd road_safety_multi_object_detection
   git init
   git add .
   git commit -m "Initial commit: Road Safety Multi-Object Detection"
   ```
2. Create a repository on GitHub (e.g. `road-safety-multi-object-detection`) and follow instructions to add remote:
   ```bash
   git remote add origin git@github.com:YOUR_USERNAME/road-safety-multi-object-detection.git
   git branch -M main
   git push -u origin main
   ```

## Notes for Temple Allen / Recruiters
- This project demonstrates: real-time detection (cars + persons), model export (ONNX), optimization path to TensorRT, edge readiness, and ROS2 publish/subscribe scaffold for integration into robotic systems.

## References / Datasets
- COCO: https://cocodataset.org
- BDD100K: https://bdd-data.berkeley.edu
- Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
