from django.urls import path
from . import views

urlpatterns = [
    path('', views.listar_alunos, name='listar_alunos'),
    path('cadastrar/', views.cadastrar_aluno, name='cadastrar_aluno'),
    path('editar/<int:id>/', views.editar_aluno, name='editar_aluno'),
    path('remover/<int:id>/', views.remover_aluno, name='remover_aluno'),
]