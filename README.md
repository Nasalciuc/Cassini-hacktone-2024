# Cassini Hackathon 2024 - YOLO Object Detection

This project was developed for the Cassini Hackathon 2024, focusing on object detection using YOLO v11 for:
- Military drone detection
- Error detection in images/video

## Project Structure

```
├── train.py              # Main training script
├── *.pt files            # PyTorch model weights (best/last checkpoints)
├── drone_mil.v1i.yolov11/    # Military drone detection dataset
├── FindError.v4i.yolov11/    # Error detection dataset
├── runs/                 # Training results and predictions
├── video/               # Test videos (DJI drone footage)
└── yolo11n_ncnn_model/  # NCNN optimized model
```

## Features

- **Drone Detection**: Military applications using YOLO v11
- **Error Detection**: Automated error identification in visual data
- **Multiple Model Variants**: Different model sizes (nano, small, medium)
- **Video Processing**: Real-time detection on drone footage

## Models

- `yolo11n.pt` - YOLO v11 Nano (fastest)
- `yolo11s.pt` - YOLO v11 Small (balanced)
- Various trained models with different configurations

## Usage

```bash
# Training
python train.py

# Inference
# Use the trained models in runs/detect/ for predictions
```

## Dataset Information

### Military Drone Dataset
- **Source**: drone_mil.v1i.yolov11
- **Classes**: Military drone detection
- **Format**: YOLO format with train/valid/test splits

### Error Detection Dataset
- **Source**: FindError.v4i.yolov11
- **Classes**: Various error types
- **Format**: YOLO format with train/valid/test splits

## Results

Training results and benchmarks are stored in:
- `runs/detect/` - Prediction outputs
- `benchmarks.log` - Performance metrics

## Note

Large files (datasets, model weights, videos) are excluded from this repository due to size constraints. The training script and configuration files are included for reproducibility.

## Hackathon Context

Developed for Cassini Hackathon 2024 - Space Technology and Earth Observation challenges.