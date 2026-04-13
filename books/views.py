from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Avg
from .models import Book, Review
from users.models import CustomUser

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    reviews = book.reviews.select_related('reviwer').order_by('-criado_em')
    
    context = {
        'book': book,
        'reviews': reviews,
    }
    
    # Average rating
    avg_rating = book.reviews.aggregate(Avg('nota'))['nota__avg']
    if avg_rating:
        book.average_rating = round(avg_rating, 1)
    else:
        book.average_rating = 0
    
    if request.method == 'POST' and request.user.is_authenticated:
        nota = int(request.POST['nota'])
        comentario = request.POST.get('comentario', '').strip()
        
        Review.objects.create(
            book=book,
            reviwer=request.user,
            nota=nota,
            comentario=comentario
        )
        messages.success(request, 'Resenha adicionada com sucesso!')
        return redirect('book_detail', pk=pk)
    
    return render(request, 'books/book_detail.html', context)

