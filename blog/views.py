from django.shortcuts import render, redirect, get_object_or_404
from django.views import generic
from django.urls import reverse_lazy
from .models import Post, Comment, Category # <--- Importamos Category aqui
from .forms import PostForm, CommentForm

# --- VIEWS DE POSTS (Parte 1) ---

class PostListView(generic.ListView):
    model = Post
    queryset = Post.objects.order_by('-date')
    template_name = 'blog/index.html'
    context_object_name = 'posts'

class PostDetailView(generic.DetailView):
    model = Post
    template_name = 'blog/detail.html'
    context_object_name = 'post'

class PostCreateView(generic.CreateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/create.html'
    success_url = reverse_lazy('blog:index')

class PostUpdateView(generic.UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/update.html'
    
    def get_success_url(self):
        from django.urls import reverse
        return reverse('blog:detail', args=[self.object.pk])

class PostDeleteView(generic.DeleteView):
    model = Post
    template_name = 'blog/delete.html'
    success_url = reverse_lazy('blog:index')
    context_object_name = 'post'

# --- VIEWS DE COMENTÁRIOS (Parte 2) ---

def add_comment(request, pk):
    post = get_object_or_404(Post, pk=pk)
    
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user # Pega o usuário logado
            comment.save()
            return redirect('blog:detail', pk=post.pk)
    else:
        form = CommentForm()
    
    return render(request, 'blog/add_comment.html', {'form': form, 'post': post})

# --- VIEWS DE CATEGORIAS (Parte 3 - O que estava faltando) ---

# Lista todas as categorias
class CategoryListView(generic.ListView):
    model = Category
    template_name = 'blog/category_list.html'
    context_object_name = 'categories'

# Mostra os posts de uma categoria específica
def category_detail(request, pk):
    category = get_object_or_404(Category, pk=pk)
    posts = category.posts.all().order_by('-date')
    
    # Reutiliza o index.html para mostrar a lista
    return render(request, 'blog/index.html', {'posts': posts, 'category': category})