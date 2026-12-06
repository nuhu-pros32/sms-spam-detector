import streamlit as st 
import joblib 

model = joblib.load('spam_model.pkl')
vectorizer = joblib.load('vectorizer.pkl')

st.title("SMS Spam Detector")
st.write("Type any message, I will tell you if it is SPAM or NOT SPAM")

message = st.text_area("Enter your message here:")

if st.button("Check Message"):
    if message == "":
        st.warning("Please type a message first")
    else:
        clean = message.lower()
        message_vector = vectorizer.transform([clean])
        prediction = model.predict(message_vector)[0]

        if prediction == 1:
            st.error("This message is SPAM!")
        else:
            st.success("This is NOT SPAM - Normal message")