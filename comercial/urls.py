from django.urls import path
from . import views

urlpatterns = [

    path('', views.listar_produtos, name='listagem_produtos'),
    
    path('adicionar/', views.adicionar_produto, name='adicionar_produto'),
    
    path('editar/<int:pk>/', views.editar_produto, name='editar_produto'),

    path('excluir/<int:pk>/', views.excluir_produto, name='excluir_produto'),

    path('detalhe/<int:pk>/', views.detalhe_produto, name='detalhe_produto'),
]
    
