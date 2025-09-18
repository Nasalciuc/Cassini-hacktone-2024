from ultralytics import YOLO
 
# Load the model.
model = YOLO('yolo11s.pt')
 
# Training.
results = model.train(
   data='FindError.v4i.yolov11/data.yaml',
   imgsz=640,
   epochs=2,
   batch=8,
   device='cuda',
   name='yolov8n_custom')