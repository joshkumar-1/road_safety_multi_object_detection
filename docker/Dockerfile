FROM python:3.10-slim
RUN apt-get update && apt-get install -y libgl1-mesa-glx ffmpeg
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . /app
CMD ["python","src/infer.py","--weights","runs/detect/train/weights/best.pt","--source","0"]
