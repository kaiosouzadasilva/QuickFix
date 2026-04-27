from django.contrib import admin
from .models import Profissional, OrdemServico, LaudoTecnico


@admin.register(Profissional)
class ProfissionalAdmin(admin.ModelAdmin):
    list_display = ('get_username', 'especialidade')
    search_fields = ('usuario__username', 'especialidade')
    
    def get_username(self, obj):
        return obj.usuario.username
    get_username.short_description = 'Usuário'


@admin.register(OrdemServico)
class OrdemServicoAdmin(admin.ModelAdmin):
    list_display = ('id', 'area', 'get_cliente', 'status', 'data_criacao')
    list_filter = ('status', 'area', 'data_criacao')
    search_fields = ('cliente__username', 'resumo_conversa')
    readonly_fields = ('data_criacao',)
    
    def get_cliente(self, obj):
        return obj.cliente.username
    get_cliente.short_description = 'Cliente'


@admin.register(LaudoTecnico)
class LaudoTecnicoAdmin(admin.ModelAdmin):
    list_display = ('ordem_servico', 'data_criacao')
    search_fields = ('ordem_servico__id', 'texto_tecnico')
    readonly_fields = ('data_criacao', 'data_atualizacao')
