from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name

class Post(models.Model):
    title = models.CharField(max_length=200) # Título do post
    content = models.TextField()             # Conteúdo (HTML)
    date = models.DateTimeField(auto_now_add=True) # Data automática
    categories = models.ManyToManyField(Category, related_name='posts')
    def __str__(self):
        return self.title

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    date = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-date'] # Ordena do mais recente para o mais antigo

    def __str__(self):
        return f'Comentário de {self.author} em {self.post}'