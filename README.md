# Plant Disease Detection Using Deep Learning

## Overview
This project is a plant disease classification system built with deep learning. It uses the PlantVillage dataset and a transfer learning approach with MobileNetV2 to classify leaf images into healthy or diseased categories for pepper, potato, and tomato plants.

The repository includes scripts for training, evaluating, predicting on a single image, and generating a short disease report with treatment guidance.

## Purpose
The goal of the project is to help identify common plant diseases from leaf images early and consistently. Early identification can support faster treatment decisions, reduce crop loss, and improve agricultural productivity.

## Features
| Feature | Description |
| --- | --- |
| Multi-class disease classification | Predicts plant disease or healthy status from leaf images. |
| Transfer learning | Uses MobileNetV2 pretrained on ImageNet for faster and stronger training. |
| Training history plots | Saves accuracy and loss plots after training. |
| Validation evaluation | Produces accuracy, classification report, and confusion matrix. |
| Single-image prediction | Classifies a test image and shows prediction confidence. |
| Disease information output | Displays disease cause and treatment guidance for supported classes. |
| Saved model artifacts | Stores the best model weights and class names for reuse. |

## Tech Stack
| Component | Technology |
| --- | --- |
| Programming language | Python |
| Deep learning framework | PyTorch |
| Computer vision utilities | torchvision |
| Numerical processing | NumPy |
| Visualization | Matplotlib, Seaborn |
| Metrics and reporting | scikit-learn |
| Image handling | Pillow (PIL) |
| Model architecture | MobileNetV2 |
| Dataset | PlantVillage |

## Project Structure
```text
Plant Disease detection/
├── disease_info.py          # Disease descriptions and treatment information
├── evaluate.py              # Validation evaluation and confusion matrix generation
├── predict.py               # Single-image prediction script
├── report.py                # Generates a Word report from the prediction output
├── train.py                 # Model training script
├── dataset/
│   └── PlantVillage/        # Training dataset organized by class folders
├── models/
│   ├── best_model.keras     # Saved model artifact
│   ├── best_model.pth       # Best PyTorch weights
│   └── class_names.npy      # Saved class name list
├── outputs/                 # Generated plots and prediction visuals
└── README.md                # Project documentation
```

## Dataset Classes
The current dataset includes these classes:
- Pepper__bell___Bacterial_spot
- Pepper__bell___healthy
- Potato___Early_blight
- Potato___healthy
- Potato___Late_blight
- Tomato__Target_Spot
- Tomato__Tomato_mosaic_virus
- Tomato__Tomato_YellowLeaf__Curl_Virus
- Tomato_Bacterial_spot
- Tomato_Early_blight
- Tomato_healthy
- Tomato_Late_blight
- Tomato_Leaf_Mold
- Tomato_Septoria_leaf_spot
- Tomato_Spider_mites_Two_spotted_spider_mite

## Setup Guide
### 1. Prerequisites
Install the following before running the project:
- Python 3.9 or newer
- pip
- Git
- A working PyTorch installation
- Optional: CUDA-compatible GPU for faster training

### 2. Clone or open the project
If the project is not already on your machine, clone it and open the folder in VS Code or another editor.

### 3. Install dependencies
Install the packages used by the scripts:

```bash
pip install torch torchvision numpy matplotlib seaborn scikit-learn pillow python-docx
```

If you plan to use a GPU, install the PyTorch build that matches your CUDA version from the official PyTorch installation guide.

### 4. Verify the dataset folder
Make sure the dataset is available at:

```text
dataset/PlantVillage
```

The folder should contain one subfolder per class, and each subfolder should contain image files.

### 5. Train the model
Run the training script to build the classifier and save the best weights:

```bash
python train.py
```

This script:
- creates `models/` and `outputs/` if needed,
- saves class names to `models/class_names.npy`,
- saves the best weights to `models/best_model.pth`,
- generates training accuracy and loss plots in `outputs/`.

### 6. Evaluate the model
Run the evaluation script to measure performance on the validation split:

```bash
python evaluate.py
```

This script prints:
- overall accuracy,
- classification report,
- top-performing classes,
- and saves the confusion matrix to `outputs/confusion_matrix.png`.

### 7. Predict a single image
Place a sample image in the project folder and make sure the file name matches the one used in `predict.py`.

```bash
python predict.py
```

The script:
- loads the best saved weights,
- predicts the disease class,
- prints confidence,
- shows disease information when available,
- and saves a prediction chart to `outputs/prediction_chart.png`.

### 8. Generate the report
Run the report script to generate the Word document output:

```bash
python report.py
```

## Useful Tips
- Keep the same class folder names when adding or reorganizing dataset images, because the model class order comes from the folder names.
- If you retrain the model, keep `models/class_names.npy` and `models/best_model.pth` together so prediction stays consistent.
- The prediction script expects a local test image path. If you change the image name, update the path in `predict.py`.
- For faster training, use a GPU-enabled PyTorch install.
- Generated files in `models/` and `outputs/` can be recreated at any time by rerunning the scripts.

## Conclusion
This project provides a complete deep learning workflow for plant disease detection: dataset loading, transfer learning training, validation evaluation, single-image inference, and result reporting. It is a practical baseline for agricultural decision support and can be extended with more crops, more diseases, or a web or mobile interface.

## Contact Info for Support
For support, please replace the placeholders below with your real project contact details:
- Author: Rohit Kumar Adak
- Email: rohitadak0@gmail.com
- LinkedIn: https://www.linkedin.com/in/rohit-kumar-adak-02b0342b3/
- GitHub: https://github.com/rka2005

If you want, you can also add a short note here for project supervision, coursework, or deployment support.
