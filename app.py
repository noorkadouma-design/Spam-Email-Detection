
import sys
import subprocess

subprocess.check_call([
    sys.executable, "-m", "pip", "install", "joblib"
])

import streamlit as st
import joblib
model = joblib.load("spam_classifier.joblib")

st.title("Spam Message Detector")
st.write("Enter a message to check if it is Spam or Not Spam")

message = st.text_area("Write your message here:")

if st.button("Check Message"):
    if message.strip():
        prediction = model.predict([message])[0]

        if prediction == 1:
            st.error("This message is Spam!")
        else:
            st.success("This message is Not Spam!")
    else:
        st.warning("Please enter a message.")
