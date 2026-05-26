import ollama
import tkinter as tk
from tkinter import scrolledtext

def send_message():
    user_input = entry.get()
    chat_box.insert(tk.END, "You: " + user_input + "\n")

    response = ollama.chat(
        model="mybot",
        messages=[{"role": "user", "content": user_input}]
    )

    chat_box.insert(tk.END, "Bot: " + response["message"]["content"] + "\n\n")
    entry.delete(0, tk.END)

window = tk.Tk()
window.title("My Offline AI Chatbot")

chat_box = scrolledtext.ScrolledText(window, wrap=tk.WORD, width=55, height=20)
chat_box.pack(padx=10, pady=10)

entry = tk.Entry(window, width=40)
entry.pack(side=tk.LEFT, padx=10)

send_btn = tk.Button(window, text="Send", command=send_message)
send_btn.pack(side=tk.LEFT)

window.mainloop()
