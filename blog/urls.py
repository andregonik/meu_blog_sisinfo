from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    # Página Inicial (Lista de posts)
    path('', views.index, name='index'),

    # Página de Detalhes (ex: /post/1/)
    path('post/<int:pk>/', views.detail, name='detail'),

    # Página de Criação (ex: /create/)
    path('create/', views.create, name='create'),

    # Página de Edição (ex: /update/1/)
    path('update/<int:pk>/', views.update, name='update'),

    # Página de Remoção (ex: /delete/1/)
    path('delete/<int:pk>/', views.delete, name='delete'),
]