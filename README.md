# 🤖 Pro Offline AI Chatbot (Speech-Enabled)

A high-performance, fully private AI chatbot featuring a **ChatGPT-inspired Web Portal** and **built-in Voice Recognition**. This project is engineered to run complex LLMs like Llama 3.1 on local hardware while maintaining absolute data privacy.

---

## 🏗️ Project Structure
To keep the application professional and scalable, the codebase is split into two specialized modules:
- **`core.py` (The Engine):** Manages the Ollama API connection, implements "Sliding Window" memory, and handles the Speech-to-Text processing.
- **`web.py` (The Interface):** A Flask-based web server that renders the modern UI and handles real-time token streaming to the browser.
- **`Modelfile`:** Contains the system instructions and personality parameters for the local AI.

---

## 🌟 Key Features
- **100% Private & Offline:** Powered by Ollama. No data ever leaves your local machine.
- **Real-Time Streaming:** Responses appear "letter-by-letter" using the Fetch Stream API for a premium user experience.
- **Intelligent Context Management:** Implements a sliding-window memory buffer to prevent hardware crashes (Status 500) during long conversations.
- **Voice Interface:** Built-in microphone support for hands-free interaction.
- **Modern UI:** Responsive, dark-themed dashboard optimized for both desktop and mobile views.

---

## 🛠️ How It Works (The Tech Stack)

### **The Backend (Python & Ollama)**
The system uses the `ollama` Python library to communicate with the local runner. To ensure stability on consumer-grade laptops (like HP or Dell), the `ChatEngine` in `core.py` limits the history sent to the model. By only sending the last 5-6 messages, we prevent the RAM/VRAM from overflowing.

### **The Frontend (HTML5 / CSS3 / JS)**
The UI mimics the ChatGPT layout. When a user sends a message, JavaScript opens a **Stream Reader**. Instead of waiting for the full answer, the UI updates as each word is generated, making the bot feel significantly faster.

---

## ⚙️ Installation & Setup

### 1. Prerequisites
- **Python 3.10+**
- **Ollama Engine:** Download from [ollama.com](https://ollama.com).
- **Hardware:** 8GB RAM minimum (16GB recommended for 8B models).

### 2. Model Preparation
Download the base model and build your custom persona via the terminal:
```bash
# Pull the industry-standard Llama 3.1 model
ollama pull llama3.1

# (Optional) Create your custom bot from your Modelfile
ollama create mybot -f Modelfile
