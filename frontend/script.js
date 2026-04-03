const userInput = document.getElementById('user-input');
const sendBtn = document.getElementById('send-btn');
const chatWindow = document.getElementById('chat-window');
const quickButtons = document.querySelectorAll('.quick-btn');

// Send message to backend
async function sendMessage(text) {
    if (!text) return;

    // Show user message
    appendMessage('user-msg', text);

    try {
        const response = await fetch('http://127.0.0.1:8000/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: text })
        });

        const data = await response.json();
        appendMessage('bot-msg', data.reply);

    } catch (error) {
        appendMessage(
            'bot-msg',
            "⚠️ Server error. Please ensure FastAPI is running on port 8000."
        );
    }
}

// Append message to UI
function appendMessage(type, text) {
    const msgDiv = document.createElement('div');
    msgDiv.className = `message ${type}`;
    msgDiv.innerText = text;
    chatWindow.appendChild(msgDiv);
    chatWindow.scrollTop = chatWindow.scrollHeight;
}

// Send button click
sendBtn.addEventListener('click', () => {
    const text = userInput.value.trim();
    userInput.value = '';
    sendMessage(text);
});

// Enter key support
userInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        sendBtn.click();
    }
});

// Quick buttons click
quickButtons.forEach(button => {
    button.addEventListener('click', () => {
        sendMessage(button.innerText);
    });
});