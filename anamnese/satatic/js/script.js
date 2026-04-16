document.addEventListener('DOMContentLoaded', function() {
    const chatIcon = document.getElementById('chat-icon');
    const chatWindow = document.getElementById('chat-window');
    const closeChat = document.getElementById('close-chat');
    const chatInput = document.querySelector('.chat-input input');
    const chatButton = document.querySelector('.chat-input button');
    const chatMessages = document.getElementById('chat-messages');

    if (chatIcon) {
        chatIcon.addEventListener('click', () => {
            chatWindow.classList.toggle('hidden');
        });
    }

    if (closeChat) {
        closeChat.addEventListener('click', () => {
            chatWindow.classList.add('hidden');
        });
    }

    if (chatButton) {
        chatButton.addEventListener('click', sendMessage);
        
        if (chatInput) {
            chatInput.addEventListener('keypress', function(e) {
                if (e.key === 'Enter') {
                    sendMessage();
                }
            });
        }
    }

    function sendMessage() {
        const message = chatInput.value.trim();
        if (message) {
            const userMsg = document.createElement('p');
            userMsg.className = 'user-msg';
            userMsg.textContent = message;
            userMsg.style.cssText = 'background: #3b82f6; padding: 10px; border-radius: 8px; margin-bottom: 10px; text-align: right;';
            chatMessages.appendChild(userMsg);
            
            chatInput.value = '';
            chatMessages.scrollTop = chatMessages.scrollHeight;
            
            // Simular resposta do bot
            setTimeout(() => {
                const botMsg = document.createElement('p');
                botMsg.className = 'bot-msg';
                botMsg.textContent = 'Obrigado por sua mensagem! Um especialista responderá em breve.';
                chatMessages.appendChild(botMsg);
                chatMessages.scrollTop = chatMessages.scrollHeight;
            }, 500);
        }
    }
});
