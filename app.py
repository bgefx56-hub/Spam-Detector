import streamlit as st
from spam_detector import predict_spam

st.set_page_config(page_title="Spam Detector",page_icon="🛡️",layout="centered")
st.markdown("""
<style>
.stApp {
    background-color: #FFFFFF;
    color: #111111;
}

h1, h2, h3, p, label {
    color: #111111 !important;
}

.stButton > button {
    background-color: #111111;
    color: #FFFFFF;
    border: 1px solid #111111;
    border-radius: 6px;
    width: 100%;
    padding: 12px;
}

.stButton > button:hover {
    background-color: #333333;
    color: #FFFFFF;
}

textarea {
    border-radius: 6px !important;
}
.stTextArea textarea {
    background-color: #FFFFFF !important;
    color: #111111 !important;
    border: 1px solid #CCCCCC !important;
    border-radius: 6px !important;
}

.stTextArea textarea::placeholder {
    color: #888888 !important;
}
.stButton button p {
    color: white !important;
}
</style>
""", unsafe_allow_html=True)
st.title("🛡️Spam Detector")
st.write("This application uses a Machine learning model to classify messages as either spam or not spam(HAM).Please enter the message below.")
st.divider()
st.subheader("Analyze your message...")
text_input=st.text_area("Enter your message here :",height=150,placeholder="Type your message here...")
if st.button("Analyze.."):
    if text_input.strip():
        result=predict_spam(text_input)

        if result["status"]=="SPAM":
            st.error(result["status"])
            st.write("""
            **Security Alert**

            Our machine learning model has classified
            this message as potentially unwanted or spam.

            **Recommended Actions:**
            - Avoid clicking suspicious links.
            - Do not share personal information.
            - Verify the sender before responding.
            - Ignore suspicious prize or payment claims.
            """)
        else:
            st.success(result["status"])
            st.write("""
            **Message Analysis**

            Our machine learning model has classified
            this message as a normal message.

            **Recommended Actions:**
            - You can review the message normally.
            - Verify the sender if you don't recognize them.
            - Be careful with unexpected links or requests.e
            that a message is completely safe.
            """)

    else:
        st.warning("Please enter a message to analyze")
