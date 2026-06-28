# ♻️ Garbage Classification System using CNN

A professional Deep Learning project that classifies garbage images into six waste categories using a Convolutional Neural Network (CNN). The project also includes a user-friendly Streamlit web application for real-time image prediction.

---

##  Project Overview

Garbage classification is an important step in automated waste management and recycling systems. This project uses a CNN model to identify different types of waste from images and classify them into predefined categories.

The trained model is deployed using Streamlit, allowing users to upload an image and instantly receive the predicted waste category along with the confidence score.

---

##  Features

-  Garbage Image Classification
-  Deep Learning CNN Model
-  Streamlit Web Application
-  Upload Image for Prediction
-  Confidence Score
-  Prediction Probability Graph
-  Probability Table
-  Download Prediction Report (CSV)
-  User-Friendly Interface
-  Professional Dashboard

---

##  Dataset Classes

The model classifies garbage into the following six categories:

- 📦 Cardboard
- 🍾 Glass
- 🥫 Metal
- 📄 Paper
- 🧴 Plastic
- 🗑️ Trash

---

##  Model Architecture

The CNN model consists of:

- Conv2D Layers
- Batch Normalization
- MaxPooling Layers
- Dropout Layers
- Dense Layers
- Softmax Output Layer

Optimizer:
- Adam

Loss Function:
- Categorical Crossentropy

Evaluation Metric:
- Accuracy

---

##  Project Structure

```
Garbage-Classification-CNN/
│
├── dataset/
│   ├── cardboard/
│   ├── glass/
│   ├── metal/
│   ├── paper/
│   ├── plastic/
│   └── trash/
│
├── models/
│   └── garbage_classifier.keras
│
├── outputs/
│   ├── accuracy.png
│   └── loss.png
│
├── src/
│   ├── data_preprocessing.py
│   ├── model.py
│   ├── train.py
│   └── predict.py
│
├── app.py
├── requirements.txt
└── README.md
```

---

##  Technologies Used

- Python
- TensorFlow
- Keras
- Streamlit
- NumPy
- Pandas
- Matplotlib
- Pillow

---

##  Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Garbage-Classification-CNN.git
```

Move into the project directory:

```bash
cd Garbage-Classification-CNN
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

##   Train the Model

```bash
python src/train.py
```

The trained model will be saved inside the **models** folder.

---

##  Predict Using Python

```bash
python src/predict.py
```

---

## 🌐 Run the Streamlit App

```bash
streamlit run app.py
```

Then open your browser and visit:

```
http://localhost:8501
```

Upload an image and the model will predict the garbage category.

---

##  Outputs

The application displays:

- Uploaded Image
- Predicted Class
- Confidence Score
- Prediction Progress Bar
- Probability Graph
- Probability Table
- Downloadable CSV Report

---

##  Training Graphs

After training, the following graphs are automatically saved inside the **outputs** folder:

- Accuracy Graph
- Loss Graph

---

##  Future Improvements

- Mobile Application
- Transfer Learning (MobileNetV2)
- Real-Time Camera Prediction
- Multi-Language Support
- Cloud Deployment
- Recycling Suggestions
- Dark Mode UI

---

##  Developer

**Hania Eman**

Deep Learning | Computer Vision | Machine Learning

---

##  License

This project is developed for educational and learning purposes.

Feel free to use and improve it for research and academic projects.

---

##  Acknowledgements

Special thanks to the open-source community, TensorFlow, Streamlit, and all contributors whose tools and libraries made this project possible.