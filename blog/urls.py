from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    # Note o uso de .as_view() no final das classes
    path('', views.PostListView.as_view(), name='index'),
    path('post/<int:pk>/', views.PostDetailView.as_view(), name='detail'),
    path('create/', views.PostCreateView.as_view(), name='create'),
    path('update/<int:pk>/', views.PostUpdateView.as_view(), name='update'),
    path('delete/<int:pk>/', views.PostDeleteView.as_view(), name='delete'),
    path('post/<int:pk>/comment/', views.add_comment, name='add_comment'),
]