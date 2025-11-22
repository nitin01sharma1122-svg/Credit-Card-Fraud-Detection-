import streamlit as st
import pickle
import numpy as np

model = pickle.load(open("model.pkl", "rb"))

st.title("💳 Credit Card Fraud Detection System")

feature_names = [
  "Time" , "V1","V2","V3","V4","V5","V6","V7","V8","V9","V10",
    "V11","V12","V13","V14","V15","V16","V17","V18","V19",
    "V20","V21","V22","V23","V24","V25","V26","V27","V28","Amount"
]

user_data = []

for feature in feature_names:
    val = st.number_input(f"Enter {feature}", value=0.0)
    user_data.append(val)

# ----------- IMPORTANT -----------
# Convert list → numpy array (final_input)
final_input = np.array(user_data).reshape(1, -1)
# ---------------------------------

if st.button("Predict"):
    prediction = model.predict(final_input)

    if prediction[0] == 1:
        st.error("⚠ Fraud Transaction Detected!")
    else:
        st.success("✔ Legit Transaction")
