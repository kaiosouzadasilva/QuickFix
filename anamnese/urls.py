from django.urls import path
from . import views

urlpatterns = [
    # Homepage e páginas públicas
    path('', views.index, name='index'),
    path('servicos/', views.servicos, name='servicos'),
    path('profissionais/', views.profissionais, name='profissionais'),
    
    # Autenticação
    path('auth/registro/', views.registro, name='registro'),
    path('auth/registro-profissional/', views.registro_profissional, name='registro_profissional'),
    path('auth/login/', views.login_view, name='login'),
    path('auth/logout/', views.logout_view, name='logout'),
    
    # Área do cliente
    path('cliente/dashboard/', views.dashboard_cliente, name='dashboard_cliente'),
    path('cliente/avaliar/<int:projeto_id>/', views.avaliar_projeto, name='avaliar_projeto'),
    path('cliente/nova-anamnese/', views.escolha_area, name='escolha_area'),
    path('cliente/consultoria/<str:area_tipo>/', views.questionario_dev, name='form_dev'),
    path('cliente/diagnostico/<int:projeto_id>/', views.resultado_diagnostico, name='diagnostico'),
    path('consultor/', views.consultor, name='consultor'),
    path('profissional/dashboard/', views.dashboard_profissional, name='dashboard_profissional'),
]