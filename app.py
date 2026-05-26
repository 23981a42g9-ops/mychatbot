import ollama

print("🔥 Offline AI Chatbot (mybot)")
print("Type 'exit' to quit.\n")

while True:
    user = input("You: ")

    if user.lower() == "exit":
        break

    response = ollama.chat(
        model="mybot",
        messages=[{"role": "user", "content": user}]
    )

    print("Bot:", response["message"]["content"], "\n")
