# Demo Instructions

1. Train a small model on a subset or download a pre-trained YOLOv8 `best.pt`.
2. Place test video or connect a webcam.
3. Run:
   ```bash
   python src/infer.py --weights runs/detect/train/weights/best.pt --source 0
   ```
4. Press 'q' to quit.

Tips:
- To simulate car/person detection without dataset, run on traffic videos from public datasets (e.g., short clips from BDD100K).
- Record a short demo using `ffmpeg` or screen recorder for your README.
