from django.views import generic
from django.urls import reverse_lazy
from .models import Post
from .forms import PostForm

# VERSÃO 3: Class-Based Views (CBV)

# Listar posts (ListView)
class PostListView(generic.ListView):
    model = Post
    queryset = Post.objects.order_by('-date')
    template_name = 'blog/index.html'
    context_object_name = 'posts' # Mantém compatibilidade com nosso HTML antigo

# Detalhes (DetailView)
class PostDetailView(generic.DetailView):
    model = Post
    template_name = 'blog/detail.html'
    context_object_name = 'post'

# Criar (CreateView)
class PostCreateView(generic.CreateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/create.html'
    success_url = reverse_lazy('blog:index') # Para onde ir depois de salvar

# Editar (UpdateView)
class PostUpdateView(generic.UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/update.html'
    
    # Redireciona para o detalhe do post editado
    def get_success_url(self):
        from django.urls import reverse
        return reverse('blog:detail', args=[self.object.pk])

# Apagar (DeleteView)
class PostDeleteView(generic.DeleteView):
    model = Post
    template_name = 'blog/delete.html'
    success_url = reverse_lazy('blog:index')
    context_object_name = 'post'