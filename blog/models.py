from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=200) # Título do post
    content = models.TextField()             # Conteúdo (HTML)
    date = models.DateTimeField(auto_now_add=True) # Data automática

    def __str__(self):
        return self.title