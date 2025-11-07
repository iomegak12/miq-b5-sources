/**
 * Chat functionality with API integration
 */

const API_BASE_URL = window.location.origin;
const CHAT_ENDPOINT = `${API_BASE_URL}/api/v1/query`;

document.addEventListener('DOMContentLoaded', function() {
    initChat();
});

/**
 * Initialize chat functionality
 */
function initChat() {
    const chatForm = document.getElementById('chatForm');
    const userInput = document.getElementById('userInput');
    
    if (!chatForm || !userInput) return;
    
    chatForm.addEventListener('submit', handleChatSubmit);
    
    // Allow Ctrl/Cmd + Enter to submit
    userInput.addEventListener('keydown', function(e) {
        if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
            e.preventDefault();
            chatForm.dispatchEvent(new Event('submit'));
        }
    });
}

/**
 * Handle chat form submission
 */
async function handleChatSubmit(e) {
    e.preventDefault();
    
    const userInput = document.getElementById('userInput');
    const question = userInput.value.trim();
    
    if (!question) return;
    
    // Add user message to chat
    addMessageToChat(question, 'user');
    
    // Clear input
    userInput.value = '';
    
    // Show loading state
    setLoadingState(true);
    
    try {
        // Call API
        const response = await fetch(CHAT_ENDPOINT, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                question: question
            })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        
        if (data.success) {
            addMessageToChat(data.answer, 'bot');
        } else {
            addMessageToChat(`Sorry, there was an error: ${data.error}`, 'bot', true);
        }
        
    } catch (error) {
        console.error('Error:', error);
        addMessageToChat(
            'Sorry, I encountered an error while processing your request. Please make sure the API server is running and try again.',
            'bot',
            true
        );
    } finally {
        setLoadingState(false);
    }
}

/**
 * Add message to chat display
 */
function addMessageToChat(message, sender, isError = false) {
    const chatMessages = document.getElementById('chatMessages');
    if (!chatMessages) return;
    
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;
    
    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.textContent = sender === 'user' ? '👤' : '🤖';
    
    const content = document.createElement('div');
    content.className = 'message-content';
    
    if (isError) {
        content.style.backgroundColor = '#f8d7da';
        content.style.color = '#721c24';
    }
    
    // Convert line breaks and format text
    const formattedMessage = formatMessage(message);
    content.innerHTML = formattedMessage;
    
    messageDiv.appendChild(avatar);
    messageDiv.appendChild(content);
    
    chatMessages.appendChild(messageDiv);
    
    // Scroll to bottom
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

/**
 * Format message with basic HTML
 */
function formatMessage(message) {
    // Escape HTML
    const div = document.createElement('div');
    div.textContent = message;
    let formatted = div.innerHTML;
    
    // Convert line breaks
    formatted = formatted.replace(/\n/g, '<br>');
    
    // Convert **bold** to <strong>
    formatted = formatted.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
    
    // Convert *italic* to <em>
    formatted = formatted.replace(/\*(.*?)\*/g, '<em>$1</em>');
    
    // Convert [text](url) to links
    formatted = formatted.replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2" target="_blank">$1</a>');
    
    return formatted;
}

/**
 * Set loading state
 */
function setLoadingState(isLoading) {
    const sendButton = document.getElementById('sendButton');
    const sendButtonText = document.getElementById('sendButtonText');
    const sendButtonLoader = document.getElementById('sendButtonLoader');
    const userInput = document.getElementById('userInput');
    
    if (!sendButton || !sendButtonText || !sendButtonLoader || !userInput) return;
    
    if (isLoading) {
        sendButton.disabled = true;
        userInput.disabled = true;
        sendButtonText.style.display = 'none';
        sendButtonLoader.style.display = 'inline-block';
        
        // Add typing indicator
        addTypingIndicator();
    } else {
        sendButton.disabled = false;
        userInput.disabled = false;
        sendButtonText.style.display = 'inline';
        sendButtonLoader.style.display = 'none';
        
        // Remove typing indicator
        removeTypingIndicator();
    }
}

/**
 * Add typing indicator
 */
function addTypingIndicator() {
    const chatMessages = document.getElementById('chatMessages');
    if (!chatMessages) return;
    
    const typingDiv = document.createElement('div');
    typingDiv.className = 'message bot-message typing-indicator';
    typingDiv.id = 'typingIndicator';
    
    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.textContent = '🤖';
    
    const content = document.createElement('div');
    content.className = 'message-content';
    content.innerHTML = '<em>Thinking...</em>';
    
    typingDiv.appendChild(avatar);
    typingDiv.appendChild(content);
    
    chatMessages.appendChild(typingDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

/**
 * Remove typing indicator
 */
function removeTypingIndicator() {
    const typingIndicator = document.getElementById('typingIndicator');
    if (typingIndicator) {
        typingIndicator.remove();
    }
}

/**
 * Clear chat history
 */
function clearChat() {
    const chatMessages = document.getElementById('chatMessages');
    if (!chatMessages) return;
    
    // Keep only the welcome message
    const messages = chatMessages.querySelectorAll('.message');
    for (let i = 1; i < messages.length; i++) {
        messages[i].remove();
    }
}
