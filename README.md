# ♻️ Garbage Classification System using CNN


![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge\&logo=python)
![TensorFlow](https://img.shields.io/badge/TensorFlow-Deep%20Learning-orange?style=for-the-badge\&logo=tensorflow)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-red?style=for-the-badge\&logo=streamlit)
![License](https://img.shields.io/badge/License-Educational-green?style=for-the-badge)

###  Deep Learning Project for Intelligent Waste Classification

</div>

---

##  Project Overview

The **Garbage Classification System** is a Deep Learning application that automatically classifies garbage images into six different waste categories using a Convolutional Neural Network (CNN).

The trained model is integrated with a **Streamlit Web Application**, allowing users to upload an image and receive instant predictions with confidence scores and probability visualization.

---

##  Features

* ♻️ Garbage Image Classification
* 🧠 CNN Deep Learning Model
* 🌐 Interactive Streamlit Web Application
* 📤 Image Upload
* 🎯 Real-Time Prediction
* 📊 Prediction Confidence Score
* 📈 Probability Bar Chart
* 📋 Prediction Probability Table
* 📥 Download Prediction Report (CSV)
* 📉 Accuracy & Loss Graphs
* 🎨 Professional User Interface

---

##  Dataset Classes

The model classifies images into the following categories:

* 📦 Cardboard
* 🍾 Glass
* 🥫 Metal
* 📄 Paper
* 🧴 Plastic
* 🗑️ Trash

---

##  Model Architecture

The CNN model consists of:

* Conv2D Layers
* Batch Normalization
* MaxPooling Layers
* Dropout Layers
* Dense Layers
* Softmax Output Layer

### Optimizer

* Adam

### Loss Function

* Categorical Crossentropy

### Evaluation Metric

* Accuracy

---

##  Project Structure

```text
Garbage-Classification-CNN/
│
├── dataset/
├── models/
│   └── garbage_classifier.keras
│
├── outputs/
│   ├── accuracy.png
│   └── loss.png
│
├── src/
│   ├── model.py
│   ├── train.py
│   ├── predict.py
│   ├── evaluate.py
│   └── data_preprocessing.py
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

##  Technologies Used

* Python
* TensorFlow
* Keras
* Streamlit
* NumPy
* Pandas
* Matplotlib
* Pillow

---

##  Installation

Clone the repository

```bash
git clone https://github.com/haniaeman2026-pixel/Garbage-Classification-CNN.git
```

Move into the project folder

```bash
cd Garbage-Classification-CNN
```

Create a virtual environment

```bash
python -m venv venv
```

Activate virtual environment

### Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

##  Train the Model

```bash
python src/train.py
```

---

##  Evaluate the Model

```bash
python src/evaluate.py
```

---

##  Predict an Image

```bash
python src/predict.py
```

---

##  Run the Streamlit Application

```bash
streamlit run app.py
```

Then open:

```text
http://localhost:8501
```

---

##  Application Output

The application displays:

* Uploaded Image
* Predicted Class
* Confidence Score
* Progress Bar
* Prediction Probability Graph
* Probability Table
* CSV Report Download

---

##  Training Outputs

After training, the following files are generated automatically:

* Accuracy Graph
* Loss Graph
* Trained Model (.keras)

---

##  Future Improvements

* MobileNetV2 Transfer Learning
* Real-Time Camera Detection
* Cloud Deployment
* Mobile Application
* Recycling Suggestions
* Dark Mode
* Multi-Language Support

---

##  Developer

**Hania Eman**

Deep Learning • Computer Vision • Machine Learning • Python Developer

---

##  License

This project is developed for educational and learning purposes.

Feel free to use, modify, and improve it for academic or research work.

---

##  Acknowledgements

Special thanks to the TensorFlow, Keras, Streamlit, and Open Source communities for providing excellent tools and resources that made this project possible.

---


