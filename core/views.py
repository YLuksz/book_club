from django.shortcuts import render
from django.contrib.auth import get_user_model
from django.db.models import Count, Avg
from books.models import Book, Review
from social.models import Post
from django.http import HttpResponse

User = get_user_model()


def home(request):
    context = {}

    # Stats
    context["stats"] = {
        "total_books": Book.objects.count(),
        "total_users": User.objects.count(),
        "total_reviews": Review.objects.count(),
        "total_posts": Post.objects.count(),
    }

    # Trending books (most reviews)
    context["trending_books"] = (
        Book.objects.annotate(
            review_count=Count("reviews"), average_rating=Avg("reviews__nota")
        )
        .order_by("-review_count")[:6]
        .select_related("added_by")
    )

    # Recent posts
    context["recent_posts"] = Post.objects.select_related("user", "book").order_by(
        "-criado_em"
    )[:5]

    return render(request, "core/home.html", context)


def index(request):
    return HttpResponse("Bem-vindo ao Book Club!")
