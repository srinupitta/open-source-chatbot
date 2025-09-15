# 🧠 Local Deepseek Chatbot

A lightweight, privacy-focused AI chatbot built using [LangChain](https://www.langchain.com/), [Ollama](https://ollama.com/), and [Streamlit](https://streamlit.io/). This assistant uses the `deepseek-r1:1.5b` model (or any locally running model via Ollama) to respond to your queries with brief, informative answers.

---

## 🚀 Features

- ✅ Uses **LangChain's** modular pipeline for prompt + model + output parsing  
- ✅ Powered by **Ollama** for local LLM inference (no external API calls)  
- ✅ **Streamlit UI** for quick interaction  
- ✅ Short, concise responses (1–2 sentences)  
- ✅ Environment-configurable for flexibility  
- ✅ Tracing enabled via LangChain for debugging or experimentation

---

## 📁 Project Structure

```
.
├── app.py              # Main application file
├── .env                # Environment variables
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

---

## 🛠️ Setup Instructions

### 1. Prerequisites

- Python 3.9+
- [Ollama](https://ollama.com/download) installed and running locally
- A model like `deepseek-r1:1.5b` pulled via:
  ```bash
  ollama pull deepseek-r1:1.5b
  ```

### 2. Clone and Install

```bash
git clone https://github.com/MEDIDI-NAGENDRA/deepseek-chatbot.git
cd deepseek-chatbot

# Create virtual environment (optional)
python -m venv chatbotenv
source chatbotenv/bin/activate  # or chatbotenv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure Environment

Create a `.env` file in the root directory:

```env
LANGCHAIN_API_KEY=your_langchain_api_key  # Optional if needed for LangChain tracing
OLLAMA_MODEL=deepseek-r1:1.5b             # Or any other model available in Ollama
```

### 4. Run the App

```bash
streamlit run locallama.py
```

---

## 📦 Example `.env`

```env
LANGCHAIN_API_KEY=xyz123yourkey
OLLAMA_MODEL=deepseek-r1:1.5b
```

---

## 📸 Screenshot

![alt text](image.png)

## 🧪 License

MIT License — use freely and contribute!
