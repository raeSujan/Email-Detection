
from flask import Flask, request, jsonify, send_from_directory
import pickle
import os

app = Flask(__name__, static_folder='')

model = pickle.load(open("my_spam_model.pkl", "rb"))
vectorizer = pickle.load(open("my_vectorizer.pkl", "rb"))

print("Vectorizer vocabulary size:", len(vectorizer.vocabulary_))
@app.route("/")
def home():
    return send_from_directory("", "index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json.get("message", "")
    transformed = vectorizer.transform([data])
    result = model.predict(transformed)[0]

    return jsonify({
        "prediction": "Spam" if result == 1 else "Not Spam"
    })

if __name__ == "__main__":
    app.run(debug=True)
