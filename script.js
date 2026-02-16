const chatBox = document.getElementById('chat-box');
const userInput = document.getElementById('user-input');
const sendBtn = document.getElementById('send-btn');

const API_URL = '/chat';

/**
 * Formats message text with basic markdown-like support
 */
function formatMessage(msg) {
    if (!msg) return "";
    
    return msg
        // Format Bold (**text**)
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        // Format Bullet points (starting with - or *)
        .replace(/^[\-\*]\s+(.*)/gm, '<li>$1</li>')
        // Wrap bullet points in <ul>
        .replace(/(<li>.*<\/li>)/gms, '<ul>$1</ul>')
        // Format Emails
        .replace(/([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})/g, '<a href="mailto:$1" class="chat-link">$1</a>')
        // Format URLs (not already in href)
        .replace(/(?<!href=")(https?:\/\/[^\s]+)/g, '<a href="$1" target="_blank" class="chat-link">$1</a>')
        // Format Newlines (if not inside ul)
        .replace(/\n(?![^<li>]*<\/li>)/g, '<br>');
}

/**
 * Adds a message to the chat box
 */
async function addMessage(text, isUser = false) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${isUser ? 'user-message' : 'bot-message'}`;

    const textDiv = document.createElement('div');
    textDiv.className = 'text';

    if (isUser) {
        textDiv.textContent = text;
        messageDiv.appendChild(textDiv);
        chatBox.appendChild(messageDiv);
    } else {
        messageDiv.appendChild(textDiv);
        chatBox.appendChild(messageDiv);

        const formattedText = formatMessage(text);
        
        // Simple typewriter effect for longer responses
        if (text.length < 30) {
            textDiv.innerHTML = formattedText;
        } else {
            return new Promise((resolve) => {
                let i = 0;
                const interval = setInterval(() => {
                    // Type in chunks for better performance
                    const chunk = text.substring(0, i + 3);
                    textDiv.innerHTML = formatMessage(chunk);
                    i += 3;
                    chatBox.scrollTop = chatBox.scrollHeight;
                    if (i >= text.length) {
                        textDiv.innerHTML = formattedText;
                        clearInterval(interval);
                        resolve();
                    }
                }, 10);
            });
        }
    }

    chatBox.scrollTop = chatBox.scrollHeight;
}

function addTypingIndicator() {
    const indicator = document.createElement('div');
    indicator.className = 'message bot-message';
    indicator.id = 'typing-indicator';
    indicator.innerHTML = `
        <div class="typing-indicator">
            <span></span>
            <span></span>
            <span></span>
        </div>
    `;
    chatBox.appendChild(indicator);
    chatBox.scrollTop = chatBox.scrollHeight;
}

function removeTypingIndicator() {
    const indicator = document.getElementById('typing-indicator');
    if (indicator) indicator.remove();
}

async function handleSendMessage(specificMessage = null) {
    const message = specificMessage || userInput.value.trim();
    if (!message) return;

    if (!specificMessage) {
        userInput.value = '';
    }

    await addMessage(message, true);
    addTypingIndicator();

    try {
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: message })
        });

        const data = await response.json();
        removeTypingIndicator();

        if (data.response) {
            await addMessage(data.response);
        } else {
            await addMessage("I'm sorry, I encountered an error. Please try again.");
        }
    } catch (error) {
        console.error('Error:', error);
        removeTypingIndicator();
        await addMessage("I'm having trouble reaching my brain! Please check your internet connection.");
    }
}

function sendQuickMessage(text) {
    handleSendMessage(text);
}

sendBtn.addEventListener('click', () => handleSendMessage());

userInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') handleSendMessage();
});

// Focus input on load
window.onload = () => userInput.focus();
