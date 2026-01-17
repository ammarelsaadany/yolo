# Egyptian Coins Detection & Counting System

## 📌 Project Overview
This project is an Object Detection system built using **YOLOv8** to detect and classify Egyptian currency coins. Beyond simple detection, the system includes a logic script to **calculate the total  value** of the coins visible in the frame in real-time.

**Target Classes:**
1. One Pound (1.0 LE)
2. Half Pound (0.5 LE)
3. Quarter Pound (0.25 LE)

---

## 🚀 Features
* **Real-time Detection:** High-speed detection using YOLOv8n.
* **Total Value Calculation:** Automatically sums up the value of detected coins (e.g., 1 Pound + 0.5 Pound = **1.5 Pound**).
* **Robustness:** Trained on a custom dataset with varied angles, lighting conditions, and backgrounds.

---

## 📂 Dataset Details
* **Source:** Custom dataset collected manually using a mobile camera and webcam.
* **Size:** ~130 images (Training/Validation).
* **Preprocessing:** Images were annotated manually.
* **Augmentation:** Applied techniques to improve model generalization:
    * Horizontal Flip
    * Rotation (+/- 15 degrees)
    * Brightness adjustment

---

## 🛠️ Tech Stack
* **Language:** Python 3.10
* **Framework:** Ultralytics YOLOv8
* **Computer Vision:** OpenCV (cv2)
* **Platform:** PyCharm / Google Colab

---

## 📊 Model Training & Evaluation
The model was trained for **50 Epochs** using the `yolov8n.pt` base model.

### Training Performance

![Training Graphs](path/to/results.png)

### Model Accuracy
* **mAP50:** Achieved high precision in distinguishing between similar shapes (like 1 pound vs 0.5 pound).
* **Confusion Matrix:** Shows low error rate between classes.

---

## 📸 Screenshots & Demo

### 1. Real-time Detection

![Detection Example](screen1.PNG)
### 2. Total Value Calculation

![Total Calculation](total_screen.PNG)
