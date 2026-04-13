from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Post, Comment
from books.models import Book
from users.models import CustomUser
from django.db.models import Count

@login_required
def feed(request):
    user = request.user
    
    # Posts from users being followed + own posts + recent public posts
    following = user.seguindo.values_list('seguindo', flat=True)
    posts = Post.objects.filter(
        user__id__in=following
    ).select_related('user', 'book').order_by('-criado_em')
    
    # If few following posts, add recent popular posts
    if posts.count() < 10:
        popular_posts = Post.objects.filter(
            user__seguindo__seguidor=user
        ).annotate(
            likes=Count('id')
        ).order_by('-criado_em')[:20]
        posts = (posts | popular_posts).distinct().order_by('-criado_em')[:20]
    else:
        posts = posts[:20]
    
    # Popular books for post form
    popular_books = Book.objects.annotate(
        review_count=Count('reviews')
    ).order_by('-review_count')[:10]
    
    if request.method == 'POST':
        content = request.POST.get('content', '').strip()
        book_id = request.POST.get('book')
        
        if content:
            Post.objects.create(
                user=user,
                book=Book.objects.get(id=book_id) if book_id else None,
                content=content
            )
            return redirect('feed')
    
    context = {
        'posts': posts,
        'popular_books': popular_books,
    }
    return render(request, 'social/feed.html', context)

