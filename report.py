from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from docx.shared import Inches
import os

doc=Document()
title=doc.add_heading('Plant Disease Detection Using Deep Learning',0)
title.alignment=WD_PARAGRAPH_ALIGNMENT.CENTER
p=doc.add_paragraph()
p.add_run("Project Report\n").bold=True
p.add_run("Objective: Develop a CNN-based image classification system to identify common plant diseases from leaf images with at least 90% accuracy.\n")

sections=[
("1. Problem Statement",
"Farmers often struggle to identify plant diseases at an early stage, leading to crop losses and reduced productivity. This project develops an AI-based image classification system that automatically detects diseases from plant leaf images."),
("2. Objectives",
"- Collect and preprocess a labeled plant leaf dataset.\n"
"- Build a CNN using transfer learning (MobileNetV2).\n"
"- Train and optimize the model.\n"
"- Evaluate performance using accuracy, loss and confusion matrix.\n"
"- Predict diseases from unseen images with confidence scores."),
("3. Dataset",
"The PlantVillage dataset containing 15 disease/healthy classes for tomato, potato and pepper plants was used. Images were resized to 224×224 pixels and normalized. Data augmentation included random horizontal flipping and random rotation."),
("4. Methodology",
"Framework: PyTorch\n"
"Architecture: MobileNetV2 (Transfer Learning)\n"
"Input Size: 224×224\n"
"Optimizer: Adam\n"
"Loss Function: CrossEntropyLoss\n"
"Epochs: 20\n"
"Batch Size: 32\n"
"Train/Validation Split: 80% / 20%\n"
"Dropout: 0.5"),
("5. Experimental Results",
"The model achieved approximately 95% validation accuracy, exceeding the project target of 90%. Validation loss continuously decreased, indicating stable convergence. The confusion matrix shows strong diagonal dominance, meaning most samples were classified correctly."),
("6. Test Prediction",
"The supplied test image was classified as Tomato Bacterial Spot with 98.90% confidence. Top-5 predictions:\n"
"1. Tomato Bacterial Spot – 98.90%\n"
"2. Tomato Yellow Leaf Curl Virus – 0.58%\n"
"3. Tomato Late Blight – 0.42%\n"
"4. Tomato Early Blight – 0.05%\n"
"5. Tomato Spider Mites – 0.03%"),
("7. Best Performing Classes",
"Based on the confusion matrix, the model performs exceptionally well on Tomato Yellow Leaf Curl Virus, Tomato Healthy, Tomato Mosaic Virus, Pepper Healthy and Tomato Bacterial Spot with very few misclassifications."),
("8. Applications",
"- Mobile disease diagnosis for farmers\n- Smart agriculture\n- Precision farming\n- Early disease monitoring\n- Decision support systems"),
("9. Limitations",
"- Performance depends on image quality.\n- Only diseases included in the dataset can be detected.\n- Real-world field conditions may require additional fine-tuning."),
("10. Future Scope",
"- Deploy as a web/mobile application.\n- Expand to more crop species.\n- Integrate treatment recommendations.\n- Support real-time camera detection.\n- Deploy on cloud/edge devices."),
("11. Conclusion",
"The proposed deep learning system successfully detects multiple plant diseases with high accuracy using transfer learning. The achieved validation accuracy (~95%) and 98.90% confidence on the sample prediction demonstrate that the model is suitable for practical agricultural decision support.")
]
for h,t in sections:
    doc.add_heading(h, level=1)
    doc.add_paragraph(t)

for img,cap in [("/mnt/data/accuracy.png","Training and Validation Accuracy"),
                ("/mnt/data/loss.png","Training and Validation Loss"),
                ("/mnt/data/confusion_matrix.png","Confusion Matrix"),
                ("/mnt/data/prediction_chart.png","Prediction Result"),
                ("/mnt/data/test.JPG","Sample Test Image")]:
    if os.path.exists(img):
        doc.add_page_break()
        doc.add_heading(cap, level=1)
        doc.add_picture(img,width=Inches(6.5))

out="/mnt/data/Plant_Disease_Detection_Project_Report.docx"
doc.save(out)
print(out)
