# 🤖 Pro Offline AI Chatbot (Speech-Enabled)

A high-performance, fully private AI chatbot with a ChatGPT-style Web Portal and built-in Voice Recognition. This project is built for professional portfolios to demonstrate full-stack integration and local LLM orchestration.

## 🌟 Key Features
- **100% Offline:** Zero data leaves your machine. Powered by Ollama & Llama 3.
- **Voice Recognition:** Integrated Browser Speech API for seamless voice-to-text.
- **Modular Architecture:** Separated logic (`core.py`) and UI (`web.py`) for enterprise scalability.
- **Modern UI:** Responsive, dark-themed Web Portal.

## 🛠️ Installation

1. **Install Ollama:** Download from [ollama.com](https://ollama.com).
2. **Setup Model:**
   ```bash
   ollama pull llama3
   ollama create mybot -f Modelfile