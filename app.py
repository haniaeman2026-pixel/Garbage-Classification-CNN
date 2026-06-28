import streamlit as st
import tensorflow as tf
import pandas as pd
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
from datetime import datetime

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Garbage Classification System",
    page_icon="♻️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================
# CUSTOM CSS
# =====================================
st.markdown("""
<style>

/* ===== GLOBAL ===== */
html, body, [class*="css"] {
    font-family: 'Segoe UI', sans-serif;
}

/* Background */
.main {
    background: linear-gradient(135deg, #f4f8fb, #e8f0ff);
}

/* Title */
h1 {
    color: #0E76A8;
    text-align: center;
    font-weight: 800;
}

/* Glass Card Style */
.card {
    background: rgba(255, 255, 255, 0.7);
    backdrop-filter: blur(10px);
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0px 8px 25px rgba(0,0,0,0.08);
    margin-bottom: 15px;
}

/* Buttons */
.stButton>button {
    width: 100%;
    border-radius: 12px;
    background: linear-gradient(90deg, #0E76A8, #1f9ed9);
    color: white;
    font-size: 16px;
    padding: 12px;
    border: none;
    transition: 0.3s;
}

.stButton>button:hover {
    transform: scale(1.02);
    background: linear-gradient(90deg, #095d86, #1677b3);
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #ffffff;
    border-right: 1px solid #eee;
}

/* Metrics */
div[data-testid="stMetric"] {
    background: white;
    padding: 15px;
    border-radius: 12px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.05);
}

/* Footer */
.footer {
    text-align: center;
    padding: 20px;
    color: gray;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)

# =====================================
# SIDEBAR
# =====================================

st.sidebar.title("♻️ Garbage Classification")

st.sidebar.markdown("---")

st.sidebar.success("🟢 CNN Model")

st.sidebar.write("""
Upload a garbage image and the trained
CNN model will classify it into one of
the six waste categories.
""")

st.sidebar.markdown("---")

st.sidebar.subheader("Supported Classes")

st.sidebar.write("📦 Cardboard")
st.sidebar.write("🍾 Glass")
st.sidebar.write("🥫 Metal")
st.sidebar.write("📄 Paper")
st.sidebar.write("🧴 Plastic")
st.sidebar.write("🗑️ Trash")

st.sidebar.markdown("---")

st.sidebar.info("""
Built using

✅ TensorFlow

✅ Streamlit

✅ Python
""")

# =====================================
# MAIN HEADER
# =====================================

st.markdown("""
<div class="card" style="text-align:center;">
    <h1>♻️ Garbage Classification System</h1>
    <p><b>AI Powered Waste Detection using CNN</b></p>
    <p>Upload an image and get instant prediction with confidence score</p>
</div>
""", unsafe_allow_html=True)

# =====================================
# DASHBOARD
# =====================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("📦 Classes", "6")

with col2:
    st.metric("🧠 Model", "CNN")

with col3:
    st.metric("🖼 Image Size", "224×224")

with col4:
    st.metric("⚡ Framework", "TensorFlow")

# =====================================
# LOAD CNN MODEL
# =====================================

@st.cache_resource
def load_model():
    try:
        model = tf.keras.models.load_model(
            "models/garbage_classifier.keras"
        )
        return model

    except Exception as e:
        st.error("❌ Unable to load model.")
        st.error(e)
        st.stop()

with st.spinner("Loading CNN Model..."):
    model = load_model()

# =====================================
# CLASS LABELS
# =====================================

classes = [
    "Cardboard",
    "Glass",
    "Metal",
    "Paper",
    "Plastic",
    "Trash"
]

# =====================================
# FILE UPLOAD
# =====================================

st.markdown('<div class="card">', unsafe_allow_html=True)

st.subheader("📤 Upload Image")

uploaded_file = st.file_uploader("Choose Image", type=["jpg","png","jpeg"])

st.markdown('</div>', unsafe_allow_html=True)

# =====================================
# IMAGE PREVIEW
# =====================================

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    left, right = st.columns([1,1])

    with left:

        st.subheader("🖼 Uploaded Image")

        st.image(
            image,
            use_container_width=True
        )

    with right:

        st.subheader("📋 Image Details")

        img_array = np.array(image)

        st.write(f"**Filename:** {uploaded_file.name}")

        st.write(
            f"**Resolution:** {image.size[0]} × {image.size[1]}"
        )

        st.write(
            f"**Color Mode:** {image.mode}"
        )

        file_size = len(uploaded_file.getvalue()) / 1024

        st.write(
            f"**File Size:** {file_size:.2f} KB"
        )

        if file_size < 500:
            st.success("✅ Good Quality Image")

        elif file_size < 2000:
            st.warning("⚠ Medium Quality Image")

        else:
            st.info("ℹ Large Image")

    st.markdown("---")

    # =====================================
# IMAGE PREPROCESSING & PREDICTION
# =====================================

    # Resize image for model
    img = image.resize((224, 224))

    img = np.array(img)

    # Remove alpha channel if exists
    if len(img.shape) == 3 and img.shape[-1] == 4:
        img = img[:, :, :3]

    # Normalize
    img = img / 255.0

    # Add batch dimension
    img = np.expand_dims(img, axis=0)

    st.markdown("### 🤖 AI Prediction")

    if st.button("🚀 Predict Garbage Type"):

        start_time = datetime.now()

        with st.spinner("Analyzing Image..."):

            prediction = model.predict(img)

        end_time = datetime.now()

        prediction_time = (
            end_time - start_time
        ).total_seconds()

        predicted_index = np.argmax(prediction)

        confidence = float(np.max(prediction) * 100)

        st.markdown("---")

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("✅ Prediction Result")

            st.success(
                f"**{classes[predicted_index]}**"
            )

            st.metric(
                "Confidence",
                f"{confidence:.2f}%"
            )

            st.metric(
                "Prediction Time",
                f"{prediction_time:.2f} sec"
            )

            st.progress(confidence / 100)

        with col2:

            st.subheader("📊 Prediction Quality")

            if confidence >= 90:

                st.success(
                    "Excellent Prediction ✅"
                )

                st.balloons()

            elif confidence >= 75:

                st.success(
                    "Very Good Prediction ✅"
                )

            elif confidence >= 60:

                st.warning(
                    "Good Prediction ⚠"
                )

            else:

                st.error(
                    "Low Confidence ❌"
                )

        st.markdown("---")

        # ==========================
        # Probability Table
        # ==========================

        st.subheader("📋 Prediction Probabilities")

        df = pd.DataFrame({

            "Class": classes,

            "Probability (%)":
            np.round(prediction[0] * 100, 2)

        })

        st.dataframe(
            df,
            use_container_width=True
        )

        # ==========================
        # Bar Chart
        # ==========================

        st.subheader("📈 Probability Chart")

        fig, ax = plt.subplots(figsize=(8,4))

        ax.bar(
            classes,
            prediction[0]
        )

        ax.set_ylabel("Probability")

        ax.set_xlabel("Classes")

        plt.xticks(rotation=20)

        st.pyplot(fig)
        # =====================================
        # TOP 3 PREDICTIONS
        # =====================================

        st.markdown("---")
        st.subheader("🏆 Top 3 Predictions")

        top3 = np.argsort(prediction[0])[::-1][:3]

        for rank, idx in enumerate(top3, start=1):
            st.write(
                f"**{rank}. {classes[idx]}** - {prediction[0][idx]*100:.2f}%"
            )
            st.progress(float(prediction[0][idx]))

        # =====================================
        # DOWNLOAD REPORT
        # =====================================

        st.markdown("---")
        st.subheader("📥 Download Report")

        csv = df.to_csv(index=False)

        st.download_button(
            label="📄 Download CSV Report",
            data=csv,
            file_name="Garbage_Classification_Report.csv",
            mime="text/csv"
        )

        # =====================================
        # RECYCLING TIPS
        # =====================================

        st.markdown("---")
        st.subheader("♻️ Recycling Tips")

        tips = {
            "Cardboard":"Flatten cardboard before recycling.",
            "Glass":"Wash glass bottles before recycling.",
            "Metal":"Recycle clean metal cans.",
            "Paper":"Keep paper dry and clean.",
            "Plastic":"Separate plastic by type before recycling.",
            "Trash":"Dispose responsibly in the correct waste bin."
        }

        impacts = {
            "Cardboard":"🌳 Saves trees and reduces landfill waste.",
            "Glass":"♻️ Glass can be recycled repeatedly.",
            "Metal":"⚡ Recycling metal saves energy.",
            "Paper":"📄 Helps reduce deforestation.",
            "Plastic":"🌍 Reduces plastic pollution.",
            "Trash":"🗑 Proper disposal keeps the environment clean."
        }

        predicted_class = classes[predicted_index]

        st.success(f"💡 Tip: {tips[predicted_class]}")
        st.info(impacts[predicted_class])

# =====================================
# FOOTER
# =====================================

st.markdown("---")

st.markdown("""
## 📌 Project Information

### Garbage Classification using CNN

**Model**
- Convolutional Neural Network (CNN)

**Technology Stack**
- Python
- TensorFlow
- Streamlit
- NumPy
- Pandas
- Matplotlib
- Pillow

**Supported Classes**
- 📦 Cardboard
- 🍾 Glass
- 🥫 Metal
- 📄 Paper
- 🧴 Plastic
- 🗑️ Trash

---


<h4>👩‍💻 Developer</h4>
<b>Hania Eman</b>

<p>Deep Learning | Computer Vision | CNN Project</p>

<p>© 2026 All Rights Reserved</p>

<p>♻️ Keep Your Environment Clean</p>

</div>
""", unsafe_allow_html=True)