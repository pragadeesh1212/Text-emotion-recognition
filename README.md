---
title: AI Powered Sentiment Analysis
emoji: 👀
colorFrom: gray
colorTo: indigo
sdk: gradio
sdk_version: 5.25.2
app_file: app.py
pinned: false
license: mit
short_description: Uses LLM to classify sentiment
---

# AI-Powered Sentiment Analyzer (OpenAI)

This is a simple web-based Sentiment Analysis app powered by **OpenAI GPT** and built with **Gradio**. It takes user input and provides a sentiment classification (Positive, Negative, or Neutral), along with highlighted words or phrases that contribute to the sentiment.

---

## ✨ Features

- Uses GPT-4 for advanced sentiment analysis.
- Highlights key sentiment-contributing words or phrases.
- Supports multilingual input (default is English).
- Clean Gradio-based web interface for easy usage.

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/sentiment-analyzer-openai.git
cd sentiment-analyzer-openai
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up API Key

Create a `.env` file in the root directory and add your OpenAI key:

```
OPENAI_API_KEY=your_openai_api_key_here
```

### 4. Run the Application

```bash
python app.py
```

Visit `http://localhost:7860` in your browser to use the app.

---

## 🗂 Project Structure

```
├── app.py              # Main Python script with Gradio interface
├── .env                # Environment variables (should not be committed)
├── requirements.txt    # Dependency list
└── README.md           # Project documentation
```

---

## 🧪 Example

**Input:**

> I absolutely love the new update! It’s smooth, fast, and beautiful.

**Output:**

```
Sentiment: Positive  
Highlighted Keywords: love, smooth, fast, beautiful
```

---

## 📄 License

MIT License © 2025

---
