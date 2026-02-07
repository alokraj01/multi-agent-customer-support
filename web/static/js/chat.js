// Customer Service Chat UI

const SESSION_KEY = 'chat_session_id';

class ChatUI {
    constructor() {
        this.messagesContainer = document.getElementById('messages');
        this.chatForm = document.getElementById('chat-form');
        this.messageInput = document.getElementById('message-input');
        this.sendBtn = document.getElementById('send-btn');
        this.resetBtn = document.getElementById('reset-btn');
        this.typingIndicator = document.getElementById('typing-indicator');

        this.sessionId = localStorage.getItem(SESSION_KEY);

        this.bindEvents();
    }

    bindEvents() {
        this.chatForm.addEventListener('submit', (e) => this.handleSubmit(e));
        this.resetBtn.addEventListener('click', () => this.handleReset());
    }

    async handleSubmit(e) {
        e.preventDefault();

        const message = this.messageInput.value.trim();
        if (!message) return;

        // Add user message to UI
        this.addMessage(message, 'user');
        this.messageInput.value = '';

        // Disable input while processing
        this.setLoading(true);

        try {
            const response = await this.sendMessage(message);
            this.sessionId = response.session_id;
            localStorage.setItem(SESSION_KEY, this.sessionId);
            this.addMessage(response.response, 'assistant');
        } catch (error) {
            this.addMessage('Sorry, something went wrong. Please try again.', 'error');
            console.error('Chat error:', error);
        } finally {
            this.setLoading(false);
        }
    }

    async sendMessage(message) {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                message: message,
                session_id: this.sessionId
            }),
        });

        if (!response.ok) {
            throw new Error(`HTTP error: ${response.status}`);
        }

        return response.json();
    }

    async handleReset() {
        if (!this.sessionId) {
            this.clearMessages();
            return;
        }

        try {
            await fetch('/api/reset', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    session_id: this.sessionId
                }),
            });
        } catch (error) {
            console.error('Reset error:', error);
        }

        this.clearMessages();
    }

    clearMessages() {
        this.messagesContainer.innerHTML = '';
        this.addMessage(
            "Hello! I'm your customer service assistant. How can I help you today?",
            'assistant'
        );
    }

    addMessage(content, type) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${type}`;

        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';
        contentDiv.textContent = content;

        messageDiv.appendChild(contentDiv);
        this.messagesContainer.appendChild(messageDiv);

        // Scroll to bottom
        this.messagesContainer.scrollTop = this.messagesContainer.scrollHeight;
    }

    setLoading(loading) {
        this.sendBtn.disabled = loading;
        this.messageInput.disabled = loading;

        if (loading) {
            this.typingIndicator.classList.remove('hidden');
        } else {
            this.typingIndicator.classList.add('hidden');
            this.messageInput.focus();
        }
    }
}

// Initialize chat UI when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    new ChatUI();
});
