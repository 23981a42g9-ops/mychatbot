from flask import Flask, render_template_string, request, Response, stream_with_context
from core import ChatEngine

app = Flask(__name__)
ai_engine = ChatEngine()

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Personal AI Assistant</title>
    <style>
        :root {
            --sidebar-bg: #202123;
            --main-bg: #343541;
            --text: #ececf1;
            --accent: #10a37f;
            --bot-msg-bg: #444654;
            --border-color: #4d4d4f;
        }

        body {
            font-family: 'Segoe UI', sans-serif;
            background: var(--main-bg);
            color: var(--text);
            margin: 0;
            display: flex;
            height: 100vh;
            overflow: hidden;
        }

        .sidebar {
            width: 260px;
            background: var(--sidebar-bg);
            padding: 15px;
            display: flex;
            flex-direction: column;
            border-right: 1px solid rgba(255,255,255,0.1);
        }

        .new-chat-btn {
            border: 1px solid var(--border-color);
            padding: 12px;
            border-radius: 6px;
            cursor: pointer;
            font-size: 14px;
            transition: 0.2s;
            text-align: center;
        }
        .new-chat-btn:hover { background: #2b2c2f; }

        .chat-view { flex: 1; display: flex; flex-direction: column; position: relative; }

        #chat-flow {
            flex: 1;
            overflow-y: auto;
            display: flex;
            flex-direction: column;
            scroll-behavior: smooth;
            padding-bottom: 120px;
        }

        .msg-row {
            padding: 24px 15%;
            display: flex;
            justify-content: center;
            width: 100%;
            box-sizing: border-box;
        }
        .msg-row.bot { background: var(--bot-msg-bg); }
        
        .msg-content {
            max-width: 800px;
            width: 100%;
            display: flex;
            gap: 20px;
            font-size: 16px;
            line-height: 1.6;
        }

        .avatar {
            width: 30px;
            height: 30px;
            border-radius: 2px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: bold;
            font-size: 12px;
            flex-shrink: 0;
        }
        .user-avatar { background: #5436da; color: white; }
        .bot-avatar { background: var(--accent); color: white; }

        .input-container {
            padding: 20px 0 40px 0;
            background: linear-gradient(transparent, var(--main-bg) 50%);
            width: 100%;
            display: flex;
            flex-direction: column;
            align-items: center;
            position: absolute;
            bottom: 0;
        }

        .input-box {
            max-width: 768px;
            width: 90%;
            background: #40414f;
            border-radius: 12px;
            box-shadow: 0 0 15px rgba(0,0,0,0.2);
            display: flex;
            align-items: center;
            padding: 8px 15px;
        }

        input {
            flex: 1;
            background: transparent;
            border: none;
            color: white;
            padding: 12px;
            font-size: 16px;
            outline: none;
        }

        .action-btn { background: transparent; border: none; color: #8e8ea0; cursor: pointer; padding: 5px; font-size: 18px;}
        .action-btn:hover { color: var(--accent); }
    </style>
</head>
<body>

    <div class="sidebar">
        <div class="new-chat-btn" onclick="location.reload()">+ New Chat</div>
        <div style="margin-top: auto; font-size: 12px; color: #8e8ea0; padding: 10px;">
            Model: <b>mybot</b><br>Memory: <b>Enabled</b>
        </div>
    </div>

    <div class="chat-view">
        <div id="chat-flow">
            <div class="msg-row bot">
                <div class="msg-content">
                    <div class="avatar bot-avatar">AI</div>
                    <div>Hello! I can now remember our conversation and read your files. Click 📎 to upload.</div>
                </div>
            </div>
        </div>

        <div class="input-container">
            <div class="input-box">
                <input type="file" id="fileInput" style="display:none" onchange="handleFile(this)">
                <button class="action-btn" onclick="document.getElementById('fileInput').click()" title="Attach File">📎</button>
                
                <button class="action-btn" onclick="startVoice()">🎤</button>
                <input type="text" id="userInput" placeholder="Send a message..." onkeypress="if(event.key==='Enter') sendMessage()">
                <button class="action-btn" onclick="sendMessage()" style="color: var(--accent)">➤</button>
            </div>
        </div>
    </div>

    <script>
        const flow = document.getElementById('chat-flow');
        const input = document.getElementById('userInput');

        function createMessageRow(role) {
            const row = document.createElement('div');
            row.className = `msg-row ${role}`;
            row.innerHTML = `
                <div class="msg-content">
                    <div class="avatar ${role}-avatar">${role === 'user' ? 'U' : 'AI'}</div>
                    <div class="text-target"></div>
                </div>`;
            flow.appendChild(row);
            return row.querySelector('.text-target');
        }

        async function handleFile(el) {
            const file = el.files[0];
            if (!file) return;
            const reader = new FileReader();
            reader.onload = (e) => {
                const content = e.target.result;
                // Automatically send the file content to AI
                executeChat(`[File: ${file.name}] Content: ${content}`, `Uploaded file: ${file.name}`);
            };
            reader.readAsText(file);
        }

        async function sendMessage() {
            const val = input.value.trim();
            if(!val) return;
            input.value = '';
            executeChat(val, val);
        }

        async function executeChat(prompt, displayLabel) {
            const userTarget = createMessageRow('user');
            userTarget.innerText = displayLabel;
            flow.scrollTop = flow.scrollHeight;

            const botTarget = createMessageRow('bot');

            try {
                const response = await fetch('/chat', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({prompt: prompt})
                });

                const reader = response.body.getReader();
                const decoder = new TextDecoder();

                while (true) {
                    const { done, value } = await reader.read();
                    if (done) break;
                    botTarget.innerText += decoder.decode(value, { stream: true });
                    flow.scrollTop = flow.scrollHeight;
                }
            } catch (err) {
                botTarget.innerText = "⚠️ Error connecting to server.";
            }
        }

        function startVoice() {
            const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
            recognition.onstart = () => { input.placeholder = "Listening..."; };
            recognition.onresult = (e) => {
                input.value = e.results[0][0].transcript;
                sendMessage();
            };
            recognition.start();
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/chat', methods=['POST'])
def chat():
    user_prompt = request.json.get('prompt')
    if not user_prompt:
        return Response("Empty Input", status=400)
    return Response(stream_with_context(ai_engine.stream_response(user_prompt)), mimetype='text/plain')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)