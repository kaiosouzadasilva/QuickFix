from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Avg
from .models import Projeto, Profissional

def index(request):
    """Homepage principal"""
    profissionais_count = Profissional.objects.filter(disponivel=True).count()
    projetos_total = Projeto.objects.count()
    profissionais_online = Profissional.objects.filter(disponivel=True).count()
    
    context = {
        'profissionais_count': profissionais_count,
        'projetos_total': projetos_total,
        'profissionais_online': profissionais_online,
    }
    return render(request, 'anamnese/index.html', context)

def servicos(request):
    """Página com todos os serviços"""
    servicos_lista = [
        {
            'titulo': 'Manutenção de Computadores',
            'descricao': 'Conserto, upgrade e otimização de PCs e notebooks. Diagnóstico rápido e solução eficiente.',
            'icone': 'fas fa-tools',
            'prazo': '1-3 dias',
            'items': ['Limpeza e otimização', 'Troca de peças', 'Backup de dados', 'Instalação de software'],
            'url_name': 'form_dev',
            'url_param': 'manutencao'
        },
        {
            'titulo': 'Rede de Computadores',
            'descricao': 'Instalação e configuração de redes cabeadas e Wi-Fi. Segurança e estabilidade garantidas.',
            'icone': 'fas fa-network-wired',
            'prazo': '2-5 dias',
            'items': ['Instalação Wi-Fi', 'Cabeamento estruturado', 'Configuração de roteadores', 'Segurança de rede'],
            'url_name': 'form_dev',
            'url_param': 'redes'
        },
        {
            'titulo': 'Desenvolvimento Web',
            'descricao': 'Criação de sites modernos e responsivos. Do institucional ao e-commerce completo.',
            'icone': 'fas fa-globe',
            'prazo': '7-30 dias',
            'items': ['Sites institucionais', 'E-commerce', 'Landing pages', 'Sistemas web'],
            'url_name': 'form_dev',
            'url_param': 'web'
        },
        {
            'titulo': 'Desenvolvimento Mobile',
            'descricao': 'Aplicativos nativos e híbridos para Android e iOS. Soluções mobile completas.',
            'icone': 'fas fa-mobile-alt',
            'prazo': '15-60 dias',
            'items': ['Apps Android/iOS', 'Design moderno', 'Integração com APIs', 'Manutenção'],
            'url_name': 'form_dev',
            'url_param': 'mobile'
        },
    ]
    
    return render(request, 'anamnese/servicos.html', {'servicos': servicos_lista})

def profissionais(request):
    """Página com profissionais disponíveis"""
    profissionais_list = Profissional.objects.filter(disponivel=True).order_by('-rating')
    
    context = {
        'profissionais': profissionais_list,
        'total_profissionais': profissionais_list.count(),
    }
    return render(request, 'anamnese/profissionais.html', context)

def registro(request):
    """Registro de novo cliente"""
    if request.method == 'POST':
        nome_completo = request.POST.get('nome_completo')
        email = request.POST.get('email')
        telefone = request.POST.get('telefone')
        empresa = request.POST.get('empresa')
        senha = request.POST.get('senha')
        
        if User.objects.filter(email=email).exists():
            return render(request, 'anamnese/registro.html', {'erro': 'Email já cadastrado'})
        
        primeiro_nome = nome_completo.split()[0]
        ultimo_nome = ' '.join(nome_completo.split()[1:]) if len(nome_completo.split()) > 1 else ''
        
        user = User.objects.create_user(
            username=email,
            email=email,
            password=senha,
            first_name=primeiro_nome,
            last_name=ultimo_nome
        )
        
        login(request, user)
        return redirect('dashboard_cliente')
    
    return render(request, 'anamnese/registro.html')

def logout_view(request):
    """Logout do cliente"""
    logout(request)
    return redirect('index')

def login_view(request):
    """Login do cliente"""
    if request.method == 'POST':
        email = request.POST.get('email')
        senha = request.POST.get('senha')
        
        user = authenticate(request, username=email, password=senha)
        
        if user is not None:
            login(request, user)
            return redirect('dashboard_cliente')
        else:
            return render(request, 'anamnese/login.html', {'erro': 'Email ou senha inválidos'})
    
    return render(request, 'anamnese/login.html')

def registro_profissional(request):
    """Registro de novo profissional"""
    if request.method == 'POST':
        nome_completo = request.POST.get('nome_completo')
        email = request.POST.get('email')
        especialidade = request.POST.get('especialidade')
        bio = request.POST.get('bio')
        skills = request.POST.get('skills')
        whatsapp = request.POST.get('whatsapp')
        instagram = request.POST.get('instagram')
        linkedin = request.POST.get('linkedin')
        portfolio = request.POST.get('portfolio')
        email_profissional = request.POST.get('email_profissional')
        senha = request.POST.get('senha')
        
        if User.objects.filter(email=email).exists():
            return render(request, 'anamnese/registro_profissional.html', {'erro': 'Email já cadastrado'})
        
        primeiro_nome = nome_completo.split()[0]
        ultimo_nome = ' '.join(nome_completo.split()[1:]) if len(nome_completo.split()) > 1 else ''
        
        user = User.objects.create_user(
            username=email,
            email=email,
            password=senha,
            first_name=primeiro_nome,
            last_name=ultimo_nome
        )
        
        profissional = Profissional.objects.create(
            usuario=user,
            especialidade=especialidade,
            bio=bio,
            skills=skills,
            whatsapp=whatsapp,
            instagram=instagram,
            linkedin=linkedin,
            portfolio=portfolio,
            email_profissional=email_profissional,
        )
        
        login(request, user)
        return redirect('dashboard_profissional')  # Assumindo que haverá um dashboard para profissional
    
    return render(request, 'anamnese/registro_profissional.html')

@login_required(login_url='login')
def dashboard_cliente(request):
    """Dashboard do cliente com seus projetos"""
    meus_projetos = Projeto.objects.filter(cliente=request.user)
    
    context = {
        'projetos': meus_projetos,
        'total_projetos': meus_projetos.count(),
        'em_analise': meus_projetos.filter(status='ANALISE').count(),
        'em_andamento': meus_projetos.filter(status='ANDAMENTO').count(),
        'concluidos': meus_projetos.filter(status='CONCLUIDO').count(),
        'projetos_concluidos': meus_projetos.filter(status='CONCLUIDO'),
    }
    return render(request, 'anamnese/dashboard_cliente.html', context)

def escolha_area(request):
    """Escolher área para consultoria"""
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request, 'anamnese/escolha_area.html')

def questionario_dev(request, area_tipo):
    """Questionário multi-passo para diagnóstico"""
    if not request.user.is_authenticated:
        return redirect('login')
    
    if request.method == 'POST':
        objetivo = request.POST.get('objetivo')
        publico = request.POST.get('publico')
        integracao = request.POST.get('integracao')
        expectativa = request.POST.get('expectativa')

        # Gerar diagnóstico automático baseado nas respostas
        projeto = Projeto.objects.create(
            cliente=request.user,
            area=area_tipo.upper(),
            resumo_conversa=f"OBJETIVO: {objetivo} | PÚBLICO: {publico} | INTEGRAÇÕES: {integracao} | EXPECTATIVA: {expectativa}",
            status='ANALISE',
            complexidade=calcular_complexidade(objetivo, publico, integracao),
            prioridade=calcular_prioridade(expectativa),
        )
        return redirect('diagnostico', projeto_id=projeto.id)
    
    return render(request, 'anamnese/form_dev.html', {'area': area_tipo})

def resultado_diagnostico(request, projeto_id):
    """Resultado do diagnóstico com orçamento estimado"""
    if not request.user.is_authenticated:
        return redirect('login')
    
    projeto = get_object_or_404(Projeto, id=projeto_id, cliente=request.user)
    
    # Gerar estimativa automática
    estimativa = gerar_estimativa(projeto)
    
    context = {
        'projeto': projeto,
        'titulo_entrega': "Plano Estratégico de Desenvolvimento",
        'estimativa': estimativa,
        'beneficios': [
            "Arquitetura escalável focada no seu público.",
            "Design exclusivo baseado na identidade da sua marca.",
            "Otimização de performance e segurança de dados."
        ]
    }
@login_required(login_url='login')
def avaliar_projeto(request, projeto_id):
    """Avaliar projeto concluído"""
    projeto = get_object_or_404(Projeto, id=projeto_id, cliente=request.user, status='CONCLUIDO')
    
    if request.method == 'POST':
        avaliacao = request.POST.get('avaliacao')
        comentario = request.POST.get('comentario')
        
        if avaliacao:
            projeto.avaliacao_cliente = int(avaliacao)
            projeto.comentario_cliente = comentario
            projeto.save()
            
            # Atualizar rating do profissional
            if projeto.profissional_atribuido:
                profissional = projeto.profissional_atribuido
                projetos_avaliados = Projeto.objects.filter(profissional_atribuido=profissional, status='CONCLUIDO', avaliacao_cliente__isnull=False)
                novo_rating = projetos_avaliados.aggregate(Avg('avaliacao_cliente'))['avaliacao_cliente__avg'] or 5.0
                profissional.rating = round(novo_rating, 1)
                profissional.save()
    
    return redirect('dashboard_cliente')

# Funções auxiliares
def calcular_complexidade(objetivo, publico, integracao):
    """Calcula complexidade baseado nas respostas"""
    nivel = 'MEDIA'
    if integracao and len(integracao) > 20:
        nivel = 'ALTA'
    elif not integracao:
        nivel = 'BAIXA'
    return nivel

def calcular_prioridade(expectativa):
    """Calcula prioridade baseado na expectativa"""
    if 'urgente' in expectativa.lower() or 'hoje' in expectativa.lower():
        return 'URGENTE'
    elif 'semana' in expectativa.lower():
        return 'MEDIA'
    return 'BAIXA'

def gerar_estimativa(projeto):
    """Gera estimativa de prazo e valor baseado na complexidade"""
    estimativas = {
        'MANUTENCAO': {
            'ALTA': {'prazo': '3-5 dias', 'minimo': 800, 'maximo': 1500},
            'MEDIA': {'prazo': '2-3 dias', 'minimo': 500, 'maximo': 900},
            'BAIXA': {'prazo': '1-2 dias', 'minimo': 300, 'maximo': 600},
        },
        'REDES': {
            'ALTA': {'prazo': '5-10 dias', 'minimo': 1500, 'maximo': 3000},
            'MEDIA': {'prazo': '3-5 dias', 'minimo': 1000, 'maximo': 2000},
            'BAIXA': {'prazo': '1-3 dias', 'minimo': 600, 'maximo': 1200},
        },
        'WEB': {
            'ALTA': {'prazo': '20-40 dias', 'minimo': 3000, 'maximo': 8000},
            'MEDIA': {'prazo': '10-20 dias', 'minimo': 1500, 'maximo': 4000},
            'BAIXA': {'prazo': '5-10 dias', 'minimo': 800, 'maximo': 2000},
        },
        'MOBILE': {
            'ALTA': {'prazo': '30-60 dias', 'minimo': 5000, 'maximo': 15000},
            'MEDIA': {'prazo': '15-30 dias', 'minimo': 2500, 'maximo': 8000},
            'BAIXA': {'prazo': '7-15 dias', 'minimo': 1500, 'maximo': 4000},
        },
    }
    
    complexidade = projeto.complexidade or 'MEDIA'
    area = projeto.area
    
    if area in estimativas and complexidade in estimativas[area]:
        est = estimativas[area][complexidade]
        projeto.prazo_estimado = est['prazo']
        projeto.valor_minimo = est['minimo']
        projeto.valor_maximo = est['maximo']
        projeto.save()
        return est
    
    return {'prazo': '7-15 dias', 'minimo': 1000, 'maximo': 3000}
