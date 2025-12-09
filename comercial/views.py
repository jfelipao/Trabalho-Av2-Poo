from django.shortcuts import render, redirect

from .models import Produto, Categoria 

def listar_produtos(request):
    produtos = Produto.objects.all().select_related('categoria') 
    
    contexto = {
        'produtos': produtos,
        'titulo': 'Listagem de Produtos' 
    }
    
    return render(request, 'comercial/listagem.html', contexto)

def adicionar_produto(request):
    if request.method == 'POST':
        categoria_id = request.POST.get('categoria')
        categoria_selecionada = None
        if categoria_id:
            try:
                categoria_selecionada = Categoria.objects.get(pk=categoria_id)
            except Categoria.DoesNotExist:
                pass 
        
        Produto.objects.create(
            categoria = categoria_selecionada, 
            descricao = request.POST.get('descricao'),
            quantidade = request.POST.get('quantidade'),
            valor = request.POST.get('valor'),
            observacao = request.POST.get('observacao'),
        )
        
        return redirect('listagem_produtos')
        
    else:

        categorias = Categoria.objects.all()
        contexto = {
            'categorias': categorias
        }
        return render(request, 'comercial/adicionar.html', contexto)

def editar_produto(request, pk):

    try:
        produto = Produto.objects.get(pk=pk)
    except Produto.DoesNotExist:

        return redirect('listagem_produtos') 
    
    if request.method == 'POST':

        categoria_id = request.POST.get('categoria')
        categoria_selecionada = None
        if categoria_id:
            try:
                categoria_selecionada = Categoria.objects.get(pk=categoria_id)
            except Categoria.DoesNotExist:
                pass
        
        produto.categoria = categoria_selecionada
        produto.descricao = request.POST.get('descricao')
        produto.quantidade = request.POST.get('quantidade')
        produto.valor = request.POST.get('valor')
        produto.observacao = request.POST.get('observacao')
        
        produto.save()

        return redirect('listagem_produtos')
        
    else:
        categorias = Categoria.objects.all()
        
        contexto = {
            'produto': produto,
            'categorias': categorias
        }
        return render(request, 'comercial/editar.html', contexto)

def excluir_produto(request, pk):
    try:
        produto = Produto.objects.get(pk=pk)
    except Produto.DoesNotExist:
        return redirect('listagem_produtos') 
    
    produto.delete()
    
    return redirect('listagem_produtos')

def detalhe_produto(request, pk):

    try:
        produto = Produto.objects.select_related('categoria').get(pk=pk)
    except Produto.DoesNotExist:
        return redirect('listagem_produtos') 
    
    contexto = {
        'produto': produto, 
    }
    
    return render(request, 'comercial/detalhe.html', contexto)