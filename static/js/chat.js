// Diana Chat Interface - JavaScript

let userProfile = {
    age: null,
    gender: null,
    weight: null,
    height: null,
    activity_level: null,
    sleep_hours: null,
    stress_level: null,
    medical_conditions: []
};

let chatHistory = [];
const API_BASE_URL = window.location.origin;

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    loadProfile();
    setupEventListeners();
    adjustTextareaHeight();
});

// Event Listeners
function setupEventListeners() {
    const chatForm = document.getElementById('chatForm');
    const profileForm = document.getElementById('profileForm');
    const messageInput = document.getElementById('messageInput');

    chatForm.addEventListener('submit', handleSendMessage);
    profileForm.addEventListener('submit', handleSaveProfile);
    
    messageInput.addEventListener('input', function() {
        adjustTextareaHeight();
        updateCharCount();
    });

    messageInput.addEventListener('keydown', function(e) {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            chatForm.dispatchEvent(new Event('submit'));
        }
    });
}

// Profile Management
function toggleProfile() {
    const panel = document.getElementById('profilePanel');
    panel.classList.toggle('active');
}

function loadProfile() {
    const saved = localStorage.getItem('dianaUserProfile');
    if (saved) {
        userProfile = JSON.parse(saved);
        populateProfileForm();
    }
}

function populateProfileForm() {
    document.getElementById('profileAge').value = userProfile.age || '';
    document.getElementById('profileGender').value = userProfile.gender || '';
    document.getElementById('profileWeight').value = userProfile.weight || '';
    document.getElementById('profileHeight').value = userProfile.height || '';
    document.getElementById('profileActivity').value = userProfile.activity_level || '';
    document.getElementById('profileSleep').value = userProfile.sleep_hours || '';
    document.getElementById('profileStress').value = userProfile.stress_level || '';
    document.getElementById('profileConditions').value = 
        Array.isArray(userProfile.medical_conditions) 
            ? userProfile.medical_conditions.join(', ') 
            : '';
}

function handleSaveProfile(e) {
    e.preventDefault();
    
    userProfile = {
        age: parseInt(document.getElementById('profileAge').value) || null,
        gender: document.getElementById('profileGender').value || null,
        weight: parseFloat(document.getElementById('profileWeight').value) || null,
        height: parseFloat(document.getElementById('profileHeight').value) || null,
        activity_level: document.getElementById('profileActivity').value || null,
        sleep_hours: parseFloat(document.getElementById('profileSleep').value) || null,
        stress_level: document.getElementById('profileStress').value || null,
        medical_conditions: document.getElementById('profileConditions').value
            .split(',')
            .map(c => c.trim())
            .filter(c => c.length > 0)
    };

    localStorage.setItem('dianaUserProfile', JSON.stringify(userProfile));
    
    // Show success message
    showToast('✅ Profile saved successfully!', 'success');
    toggleProfile();
}

// Chat Functions
async function handleSendMessage(e) {
    e.preventDefault();
    
    const messageInput = document.getElementById('messageInput');
    const message = messageInput.value.trim();
    
    if (!message) return;
    
    // Add user message to chat
    addMessage(message, 'user');
    chatHistory.push({ role: 'user', content: message });
    
    // Clear input
    messageInput.value = '';
    adjustTextareaHeight();
    updateCharCount();
    
    // Show typing indicator
    showTypingIndicator();
    
    // Send to API
    try {
        const response = await sendMessageToAPI(message);
        hideTypingIndicator();
        addMessage(response, 'diana');
        chatHistory.push({ role: 'assistant', content: response });
    } catch (error) {
        hideTypingIndicator();
        addMessage('I apologize, but I encountered an error. Please try again.', 'diana');
        console.error('Error:', error);
    }
}

async function sendMessageToAPI(message) {
    const endpoint = `${API_BASE_URL}/api/chat`;
    
    const requestBody = {
        message: message,
        user_profile: userProfile,
        chat_history: chatHistory.slice(-10) // Last 10 messages for context
    };
    
    const response = await fetch(endpoint, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(requestBody)
    });
    
    if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
    }
    
    const data = await response.json();
    return data.response || data.message || 'No response received';
}

function sendQuickMessage(message) {
    document.getElementById('messageInput').value = message;
    document.getElementById('chatForm').dispatchEvent(new Event('submit'));
}

function addMessage(content, sender) {
    const messagesContainer = document.getElementById('chatMessages');
    
    // Remove welcome message if exists
    const welcomeMessage = messagesContainer.querySelector('.welcome-message');
    if (welcomeMessage) {
        welcomeMessage.remove();
    }
    
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}`;
    
    const now = new Date();
    const timeString = now.toLocaleTimeString('en-US', { 
        hour: 'numeric', 
        minute: '2-digit',
        hour12: true 
    });
    
    const avatarLetter = sender === 'user' ? 'Y' : 'D';
    const avatarColor = sender === 'user' ? '#10B981' : '#4F46E5';
    
    // Parse and format the message content
    const formattedContent = formatMessageContent(content, sender);
    
    messageDiv.innerHTML = `
        <div class="message-avatar">${avatarLetter}</div>
        <div class="message-content">
            <div class="message-text">${formattedContent}</div>
            <span class="message-time">${timeString}</span>
        </div>
    `;
    
    messagesContainer.appendChild(messageDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function formatMessageContent(content, sender) {
    if (sender === 'user') {
        return escapeHtml(content).replace(/\n/g, '<br>');
    }
    
    // For Diana's responses, format with recommendation cards
    let formatted = escapeHtml(content);
    
    // Convert markdown-style formatting
    formatted = formatted
        .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
        .replace(/\*(.+?)\*/g, '<em>$1</em>')
        .replace(/\n\n/g, '</p><p>')
        .replace(/\n/g, '<br>');
    
    // Detect recommendation patterns and create cards
    formatted = formatRecommendations(formatted);
    
    return `<p>${formatted}</p>`;
}

function formatRecommendations(text) {
    // Pattern: Number. **Title**: details
    const recPattern = /(\d+)\.\s*\*\*([^*]+)\*\*:?\s*([^<]+?)(?=(?:\d+\.\s*\*\*|$))/g;
    
    let hasRecommendations = false;
    text = text.replace(recPattern, (match, num, title, details) => {
        hasRecommendations = true;
        return `
            <div class="recommendation-card">
                <h4>
                    <span style="background: var(--primary-color); color: white; width: 24px; height: 24px; 
                          border-radius: 50%; display: inline-flex; align-items: center; justify-content: center; 
                          font-size: 12px;">${num}</span>
                    ${title.trim()}
                </h4>
                <div style="color: var(--text-secondary); font-size: 14px; line-height: 1.6; margin-top: 8px;">
                    ${details.trim()}
                </div>
            </div>
        `;
    });
    
    return text;
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

function showTypingIndicator() {
    document.getElementById('typingIndicator').style.display = 'flex';
    const messagesContainer = document.getElementById('chatMessages');
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function hideTypingIndicator() {
    document.getElementById('typingIndicator').style.display = 'none';
}

// Utility Functions
function adjustTextareaHeight() {
    const textarea = document.getElementById('messageInput');
    textarea.style.height = 'auto';
    textarea.style.height = Math.min(textarea.scrollHeight, 120) + 'px';
}

function updateCharCount() {
    const messageInput = document.getElementById('messageInput');
    const charCount = document.getElementById('charCount');
    charCount.textContent = messageInput.value.length;
    
    const sendBtn = document.getElementById('sendBtn');
    sendBtn.disabled = messageInput.value.trim().length === 0;
}

function clearChat() {
    if (confirm('Are you sure you want to clear the chat history?')) {
        chatHistory = [];
        const messagesContainer = document.getElementById('chatMessages');
        messagesContainer.innerHTML = `
            <div class="welcome-message">
                <div class="welcome-avatar">
                    <svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
                        <circle cx="50" cy="50" r="45" fill="#4F46E5"/>
                        <text x="50" y="65" font-size="45" text-anchor="middle" fill="white" font-weight="600">D</text>
                    </svg>
                </div>
                <h2>Hello! I'm Diana 👋</h2>
                <p>Your personal AI health and longevity advisor. I provide evidence-based, detailed recommendations to help you live a longer, healthier life.</p>
                <div class="quick-actions">
                    <button class="quick-btn" onclick="sendQuickMessage('What are the key factors for longevity?')">
                        🌟 Longevity Factors
                    </button>
                    <button class="quick-btn" onclick="sendQuickMessage('Analyze my health profile')">
                        📊 Health Analysis
                    </button>
                    <button class="quick-btn" onclick="sendQuickMessage('Give me a detailed diet plan')">
                        🥗 Diet Plan
                    </button>
                    <button class="quick-btn" onclick="sendQuickMessage('What exercise routine should I follow?')">
                        💪 Exercise Plan
                    </button>
                </div>
            </div>
        `;
        showToast('Chat history cleared', 'info');
    }
}

function showToast(message, type = 'info') {
    // Simple toast notification
    const toast = document.createElement('div');
    toast.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: ${type === 'success' ? '#10B981' : type === 'error' ? '#EF4444' : '#4F46E5'};
        color: white;
        padding: 16px 24px;
        border-radius: 12px;
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.2);
        z-index: 10000;
        animation: slideInRight 0.3s ease;
        font-size: 14px;
        font-weight: 500;
    `;
    toast.textContent = message;
    
    document.body.appendChild(toast);
    
    setTimeout(() => {
        toast.style.animation = 'slideOutRight 0.3s ease';
        setTimeout(() => toast.remove(), 300);
    }, 3000);
}

// Add CSS for animations
const style = document.createElement('style');
style.textContent = `
    @keyframes slideInRight {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    @keyframes slideOutRight {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);
