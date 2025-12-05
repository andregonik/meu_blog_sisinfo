from django.shortcuts import render, redirect, get_object_or_404
from .models import Post
from .forms import PostForm # <--- Adicione isso

# LISTAGEM (Página Inicial)
def index(request):
    posts = Post.objects.all().order_by('-date')
    context = {'posts': posts}
    return render(request, 'blog/index.html', context)

# DETALHES (Ler o post completo)
def detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    context = {'post': post}
    return render(request, 'blog/detail.html', context)

# CRIAÇÃO (Novo Post)
def create(request):
    if request.method == 'POST':
        form = PostForm(request.POST) # Preenche o form com os dados enviados
        if form.is_valid():
            post = form.save()
            return redirect('blog:detail', pk=post.pk)
    else:
        form = PostForm() # Cria um form vazio
    
    return render(request, 'blog/create.html', {'form': form})

# EDIÇÃO (Atualizar Post)
def update(request, pk):
    post = get_object_or_404(Post, pk=pk)
    
    if request.method == 'POST':
        # instance=post diz para atualizar esse post específico, não criar um novo
        form = PostForm(request.POST, instance=post) 
        if form.is_valid():
            post = form.save()
            return redirect('blog:detail', pk=post.pk)
    else:
        # Preenche o formulário com os dados atuais do post
        form = PostForm(instance=post)
    
    return render(request, 'blog/update.html', {'form': form})

# REMOÇÃO (Apagar Post)
def delete(request, pk):
    post = get_object_or_404(Post, pk=pk)
    
    if request.method == 'POST':
        post.delete()
        return redirect('blog:index')
        
    return render(request, 'blog/delete.html', {'post': post})