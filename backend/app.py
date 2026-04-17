from flask import Flask, request, jsonify
from model import Summarizer

app = Flask(__name__)
summarizer = Summarizer()

@app.route("/summarize", methods=["POST"])
def summarize_text():
    data = request.get_json()
    text = data.get("text", "")

    if not text.strip():
        return jsonify({"error": "Text cannot be empty"}), 400

    summary = summarizer.summarize(text)
    return jsonify({"summary": summary})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
