from django.contrib import admin
from .models import Profissional, Projeto


@admin.register(Profissional)
class ProfissionalAdmin(admin.ModelAdmin):
    list_display = ('get_username', 'especialidade')
    search_fields = ('usuario__username', 'especialidade')
    
    def get_username(self, obj):
        return obj.usuario.username
    get_username.short_description = 'Usuário'


@admin.register(Projeto)
class ProjetoAdmin(admin.ModelAdmin):
    list_display = ('id', 'area', 'get_cliente', 'status', 'data_criacao')
    list_filter = ('status', 'area', 'data_criacao')
    search_fields = ('cliente__username', 'resumo_conversa')
    readonly_fields = ('data_criacao',)
    
    def get_cliente(self, obj):
        return obj.cliente.username
    get_cliente.short_description = 'Cliente'
