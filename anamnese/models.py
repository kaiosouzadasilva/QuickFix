from django.db import models
from django.contrib.auth.models import User

class Profissional(models.Model):
    ESPECIALIDADES = [
        ('MANUTENCAO', 'Manutenção Hardware'),
        ('REDES', 'Redes de Computadores'),
        ('WEB', 'Desenvolvimento Web'),
        ('MOBILE', 'Desenvolvimento Mobile'),
    ]
    
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    especialidade = models.CharField(max_length=20, choices=ESPECIALIDADES)
    bio = models.TextField()
    foto = models.ImageField(upload_to='profissionais/', null=True, blank=True)
    skills = models.TextField(default="", help_text="Separadas por vírgula")
    rating = models.FloatField(default=5.0)
    chamados_resolvidos = models.IntegerField(default=0)
    disponivel = models.BooleanField(default=True)

    def __str__(self):
        return self.usuario.get_full_name() or self.usuario.username
    
    class Meta:
        ordering = ['-disponivel', '-rating']

class Projeto(models.Model):
    AREAS = [
        ('WEB', 'Desenvolvimento Web'),
        ('MOBILE', 'Desenvolvimento Mobile'),
        ('REDES', 'Redes de Computadores'),
        ('MANUTENCAO', 'Manutenção Hardware'),
    ]
    
    STATUS_KANBAN = [
        ('ANALISE', 'Em Análise'),
        ('ANDAMENTO', 'Em Andamento'),
        ('CONCLUIDO', 'Concluído'),
    ]
    
    COMPLEXIDADE = [
        ('BAIXA', 'Baixa'),
        ('MEDIA', 'Média'),
        ('ALTA', 'Muito Alta'),
    ]
    
    PRIORIDADE = [
        ('BAIXA', 'Baixa'),
        ('MEDIA', 'Média'),
        ('URGENTE', 'Urgente'),
    ]

    cliente = models.ForeignKey(User, on_delete=models.CASCADE, related_name='meus_projetos')
    profissional_atribuido = models.ForeignKey(Profissional, on_delete=models.SET_NULL, null=True, blank=True, related_name='projetos')
    area = models.CharField(max_length=20, choices=AREAS)
    resumo_conversa = models.TextField("Descoberta de Necessidades")
    status = models.CharField(max_length=20, choices=STATUS_KANBAN, default='ANALISE')
    complexidade = models.CharField(max_length=10, choices=COMPLEXIDADE, null=True, blank=True)
    prioridade = models.CharField(max_length=10, choices=PRIORIDADE, null=True, blank=True)
    prazo_estimado = models.CharField(max_length=50, null=True, blank=True)
    valor_minimo = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    valor_maximo = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    data_criacao = models.DateTimeField(auto_now_add=True)
    data_atualizacao = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.area} - {self.cliente.username}"
    
    class Meta:
        ordering = ['-data_criacao']