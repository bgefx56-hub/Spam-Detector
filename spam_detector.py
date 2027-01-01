import joblib 

vectorizer=joblib.load('tfidf_vectorizer.pkl')
model=joblib.load('spam_classifier.pkl')

def predict_spam(text):
    text_vec=vectorizer.transform([text])
    prediction=model.predict(text_vec)

    if prediction[0]==1:
        return {
            "status": "SPAM",
        "message": "⚠️ This message appears to be spam. Be cautious and avoid clicking suspicious links or sharing personal information."
        }
    else:
        return {
            "status": "HAM",
        "message": "✅ This message appears to be a normal message. No spam indicators were detected."
        }