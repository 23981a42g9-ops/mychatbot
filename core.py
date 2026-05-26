import ollama
import speech_recognition as sr

class ChatEngine:
    def __init__(self, model_name="mybot"):
        self.model = model_name
        # Persists conversation across the session
        self.history = []
        # Defines the AI's core behavior
        self.system_prompt = {"role": "system", "content": "You are a helpful, concise AI assistant."}

    def stream_response(self, user_text):
        """Streams AI responses while managing local memory to prevent crashes."""
        try:
            # 1. Add current user message to history
            self.history.append({"role": "user", "content": user_text})
            
            # 2. SLIDING WINDOW MEMORY: Limit context to the system prompt + last 6 messages.
            # This provides continuity without exceeding the 'Status 500' hardware limit.
            context = [self.system_prompt] + self.history[-6:]

            stream = ollama.chat(
                model=self.model,
                messages=context,
                stream=True,
            )
            
            full_reply = ""
            for chunk in stream:
                token = chunk['message']['content']
                full_reply += token
                yield token
            
            # 3. Store AI's response in history for future turns
            self.history.append({"role": "assistant", "content": full_reply})

            # 4. Optional: Clean history if it gets excessively long to save local disk/RAM
            if len(self.history) > 30:
                self.history = self.history[-10:]

        except Exception as e:
            # Automatic recovery: Clear history on runner crash
            self.history = []
            yield f"⚠️ **Service Reset:** Local AI runner failed or timed out. Memory cleared. ({str(e)})"

    def speech_to_text(self):
        """Microphone logic with noise adjustment."""
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            try:
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = recognizer.listen(source, timeout=5)
                return recognizer.recognize_google(audio)
            except Exception:
                return None