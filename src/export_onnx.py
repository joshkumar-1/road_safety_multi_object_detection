import argparse
from ultralytics import YOLO

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--weights', type=str, required=True)
    parser.add_argument('--output', type=str, default='models/model.onnx')
    args = parser.parse_args()

    model = YOLO(args.weights)
    model.export(format='onnx', imgsz=640, opset=12, simplify=True, outfile=args.output)
    print('Exported ONNX to', args.output)

if __name__ == '__main__':
    main()
