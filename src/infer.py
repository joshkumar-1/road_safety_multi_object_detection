import argparse
import cv2
import numpy as np
from ultralytics import YOLO
from zone import check_zone_violation

def draw_zone(frame, polygon, color=(0,0,255), thickness=2):
    pts = np.array(polygon, np.int32).reshape((-1,1,2))
    cv2.polylines(frame, [pts], True, color, thickness)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--weights', type=str, default='runs/detect/train/weights/best.pt')
    parser.add_argument('--source', type=str, default='0', help='video file or camera index')
    args = parser.parse_args()

    model = YOLO(args.weights)
    src = int(args.source) if args.source.isdigit() else args.source
    cap = cv2.VideoCapture(src)

    # example hazard polygon (x,y)
    hazard_poly = [(50,50),(600,50),(600,400),(50,400)]

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        results = model(frame)[0]
        annotated = frame.copy()
        draw_zone(annotated, hazard_poly)

        for box in results.boxes:
            x1,y1,x2,y2 = map(int, box.xyxy[0])
            cls = int(box.cls[0])
            label = model.names[cls]
            cv2.rectangle(annotated,(x1,y1),(x2,y2),(0,255,0),2)
            cv2.putText(annotated,label,(x1,y1-10),cv2.FONT_HERSHEY_SIMPLEX,0.6,(255,255,255),2)
            cx, cy = (x1+x2)//2, (y1+y2)//2
            if check_zone_violation((cx,cy), hazard_poly):
                cv2.putText(annotated,'VIOLATION',(50,50),cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),3)

        cv2.imshow('Road Safety Monitor', annotated)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == '__main__':
    main()
