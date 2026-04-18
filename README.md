# 📝 Text Summarizer

A scalable **Natural Language Processing (NLP)** application that generates concise summaries from large text inputs. The project supports both **extractive** and **abstractive** summarization approaches, powered by a Flask backend and an optional Streamlit frontend.

---

## 🚀 Overview

The **Text Summarizer** is designed to help users quickly extract key information from lengthy text. It provides:

* **Abstractive summarization** using Transformer models (T5)
* **Extractive summarization** using classical NLP techniques

The system can be deployed as a web application with a user-friendly interface or used as a standalone backend API.

---

## ✨ Features

* 🔹 **Dual Summarization Modes**

  * Abstractive (Transformer-based)
  * Extractive (frequency-based sentence scoring)

* 🔹 **Backend API**

  * Built with Flask
  * Handles text processing and summarization requests

* 🔹 **Interactive Frontend**

  * Built with Streamlit
  * Simple and intuitive UI

* 🔹 **Efficient Processing**

  * Lightweight extractive pipeline
  * High-quality transformer-based summaries

* 🔹 **Modular Architecture**

  * Clean separation between backend, frontend, and model logic

---

## 🧠 How It Works

### 🔸 Abstractive Summarization

* Uses the **T5 (Text-to-Text Transfer Transformer)** model
* Generates new sentences that paraphrase the original content
* Implemented using Hugging Face Transformers

### 🔸 Extractive Summarization

* Selects the most important sentences from the input text
* Pipeline includes:

  1. Tokenization
  2. Stopword removal
  3. Word frequency calculation
  4. Sentence scoring
  5. Top sentence selection

---

## 🏗️ Project Structure

```
Text-Summarizer/
│
├── requirements.txt
│
├── backend/
│   ├── app.py          # Flask API
│   └── model.py        # T5 summarizer implementation
│
├── frontend/
│   └── streamlit_app.py # Streamlit UI
│
└── README.md
```

---

## 🛠️ Tech Stack

| Component         | Technology                     |
| ----------------- | ------------------------------ |
| Language          | Python 3.x                     |
| Backend           | Flask                          |
| Frontend          | Streamlit                      |
| NLP (Abstractive) | Hugging Face Transformers (T5) |
| NLP (Extractive)  | NLTK, Regex (`re`)             |

---

## 📦 Installation

### Prerequisites

* Python 3.8+
* pip

### Steps

1. Clone the repository:

```bash
git clone https://github.com/your-username/Text-Summarizer.git
cd Text-Summarizer
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

### Run the Backend (Flask API)

```bash
cd backend
python app.py
```

* Server will start at: `http://127.0.0.1:5000`

---

### Run the Frontend (Streamlit)

```bash
cd frontend
streamlit run streamlit_app.py
```

* Opens automatically in your browser

---

### Using the Application

1. Open the Streamlit interface
2. Enter or paste your text
3. Click **Summarize**
4. View the generated summary

---

## 🔌 API Reference

### Endpoint

```
POST /summarize
```

### Request Body

```json
{
  "text": "Your input text here"
}
```

### Response

```json
{
  "summary": "Generated summary"
}
```

---

## 📸 Example

### Input

```
Artificial Intelligence is transforming industries by enabling machines to learn from data. It allows automation of complex tasks. AI is widely used in healthcare and finance to improve efficiency and accuracy.
```

### Output

```
AI is transforming industries by enabling machines to learn from data and improve efficiency.
```

---

## 🎯 Use Cases

* 📄 Article summarization
* 📚 Academic research review
* 📰 News aggregation
* ⚡ Quick content previews
* 🧾 Document summarization

---

## ⚠️ Limitations

* Extractive mode does not paraphrase text
* Transformer models may require higher computational resources
* Performance depends on input text quality
* Limited contextual understanding in extractive approach

---

## 🔮 Future Improvements

* [ ] Multi-language support
* [ ] PDF/document upload support
* [ ] Model optimization for faster inference
* [ ] Deployment (Docker / Cloud)
* [ ] User authentication & history tracking

---

## 🤝 Contributing

Contributions are welcome and appreciated.

1. Fork the repository
2. Create a feature branch

```bash
git checkout -b feature/YourFeature
```

3. Commit changes

```bash
git commit -m "Add your feature"
```

4. Push to GitHub

```bash
git push origin feature/YourFeature
```

5. Open a Pull Request

---

## 📜 License

This project is licensed under the **MIT License**.
See the `LICENSE` file for details.

---

## 👨‍💻 Author

**Kawinkawin**
GitHub: [https://github.com/Kawinkawin](https://github.com/Kawinkawin)

---

