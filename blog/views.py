from django.shortcuts import render, redirect, get_object_or_404
from .models import Post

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
        # Pegando dados "na mão" (sem forms.py por enquanto)
        title = request.POST.get('title')
        content = request.POST.get('content')
        
        # Criando e salvando no banco
        post = Post(title=title, content=content)
        post.save()
        return redirect('blog:index')
    
    return render(request, 'blog/create.html')

# EDIÇÃO (Atualizar Post)
def update(request, pk):
    post = get_object_or_404(Post, pk=pk)
    
    if request.method == 'POST':
        post.title = request.POST.get('title')
        post.content = request.POST.get('content')
        post.save()
        return redirect('blog:detail', pk=post.pk)
        
    return render(request, 'blog/update.html', {'post': post})

# REMOÇÃO (Apagar Post)
def delete(request, pk):
    post = get_object_or_404(Post, pk=pk)
    
    if request.method == 'POST':
        post.delete()
        return redirect('blog:index')
        
    return render(request, 'blog/delete.html', {'post': post})