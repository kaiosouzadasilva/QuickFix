const chatIcon = document.getElementById('chat-icon');
const chatWindow = document.getElementById('chat-window');
const closeChat = document.getElementById('close-chat');

chatIcon.addEventListener('click', () => {
    chatWindow.classList.toggle('hidden');
});

closeChat.addEventListener('click', () => {
    chatWindow.classList.add('hidden');
});

// Função para feedback visual de mudança de status
function atualizarStatusVisual(projetoId, novoStatus) {
    const card = document.querySelector(`[data-projeto-id="${projetoId}"]`);
    if (!card) return;

    const statusBadge = card.querySelector('.status-badge');
    const progressBar = card.querySelector('.progress-fill');
    const progressText = card.querySelector('.progress-text');

    if (statusBadge && progressBar && progressText) {
        // Atualizar badge de status
        let statusColor, statusText, progressWidth;
        switch (novoStatus) {
            case 'RECEBIDO':
                statusColor = '#f59e0b';
                statusText = 'Recebido';
                progressWidth = '25%';
                break;
            case 'AGUARDANDO_ANALISE':
                statusColor = '#3b82f6';
                statusText = 'Aguardando Análise';
                progressWidth = '50%';
                break;
            case 'EM_ANDAMENTO':
                statusColor = '#f59e0b';
                statusText = 'Em Andamento';
                progressWidth = '75%';
                break;
            case 'CONCLUIDO':
                statusColor = '#10b981';
                statusText = 'Concluído';
                progressWidth = '100%';
                break;
        }

        statusBadge.style.backgroundColor = statusColor;
        statusBadge.textContent = statusText;
        progressBar.style.width = progressWidth;
        progressBar.style.backgroundColor = statusColor;
        progressText.textContent = progressWidth;

        // Adicionar animação de destaque
        card.style.animation = 'statusUpdate 0.5s ease-in-out';
        setTimeout(() => {
            card.style.animation = '';
        }, 500);
    }
}

// Simulação de atualização de status (para demonstração)
function simularAtualizacaoStatus() {
    // Esta função pode ser chamada por WebSocket ou polling
    // Por enquanto, é apenas um exemplo
    setTimeout(() => {
        atualizarStatusVisual(1, 'AGUARDANDO_ANALISE');
    }, 3000);
}

// Adicionar estilos CSS para animação
const style = document.createElement('style');
style.textContent = `
    @keyframes statusUpdate {
        0% { transform: scale(1); }
        50% { transform: scale(1.02); box-shadow: 0 0 20px rgba(59, 130, 246, 0.3); }
        100% { transform: scale(1); }
    }
`;
document.head.appendChild(style);

function initConsultorChat() {
    const consultorForm = document.getElementById('consultor-form');
    const consultorMessages = document.getElementById('consultor-messages');
    const consultorInput = document.getElementById('consultor-input');

    if (!consultorForm || !consultorMessages || !consultorInput) return;

    const respostaPadrao = 'Obrigado pela mensagem! Já estou analisando e em breve respondo com sugestões claras.';
    const respostas = [
        'Claro, vamos alinhar o melhor caminho para o seu projeto.',
        'Entendi. Me fale um pouco mais sobre o público-alvo e o prazo desejado.',
        'Perfeito, consigo ajudar com isso. Já tenho algumas ideias de solução.',
        'Essa é uma excelente pergunta. Vou explicar de forma direta e prática.',
    ];

    const criarMensagem = (texto, remetente) => {
        const mensagem = document.createElement('div');
        mensagem.style.maxWidth = '80%';
        mensagem.style.padding = '1rem 1.2rem';
        mensagem.style.borderRadius = '16px';
        mensagem.style.boxShadow = 'inset 0 0 0 1px rgba(148, 163, 184, 0.1)';
        mensagem.style.whiteSpace = 'pre-wrap';
        mensagem.style.wordBreak = 'break-word';

        if (remetente === 'user') {
            mensagem.style.alignSelf = 'flex-end';
            mensagem.style.background = '#2563eb';
            mensagem.style.color = '#ffffff';
        } else {
            mensagem.style.alignSelf = 'flex-start';
            mensagem.style.background = '#111827';
            mensagem.style.color = '#e2e8f0';
        }

        mensagem.textContent = texto;
        consultorMessages.appendChild(mensagem);
        consultorMessages.scrollTop = consultorMessages.scrollHeight;
    };

    consultorForm.addEventListener('submit', function(event) {
        event.preventDefault();
        const texto = consultorInput.value.trim();
        if (!texto) return;

        criarMensagem(texto, 'user');
        consultorInput.value = '';

        setTimeout(() => {
            const resposta = respostas[Math.floor(Math.random() * respostas.length)];
            criarMensagem(resposta, 'consultor');
        }, 500);
    });
}

// Inicializar quando o DOM estiver carregado
document.addEventListener('DOMContentLoaded', function() {
    // Adicionar data-projeto-id aos cards para identificação
    const cards = document.querySelectorAll('.grid-areas > div');
    cards.forEach((card, index) => {
        card.setAttribute('data-projeto-id', index + 1);
    });

    initConsultorChat();
});