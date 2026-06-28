
"""
===========================================
Garbage Classification System using CNN
Developer: Hania Eman
===========================================
"""

import os

print("=" * 50)
print("♻️ Garbage Classification System")
print("=" * 50)
print("Developer : Hania Eman")
print("Framework : TensorFlow + Streamlit")
print("=" * 50)

print("\nAvailable Options:")
print("1. Train Model")
print("2. Predict Image")
print("3. Launch Streamlit App")

choice = input("\nEnter your choice (1-3): ")

if choice == "1":
    os.system("python src/train.py")

elif choice == "2":
    os.system("python src/predict.py")

elif choice == "3":
    os.system("streamlit run app.py")

else:
    print("❌ Invalid Choice")

