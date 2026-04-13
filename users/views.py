from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from .models import CustomUser
from books.models import Book, Review
from social.models import Post
import uuid
from django.core.files.base import ContentFile
from django.conf import settings
import os

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'users/login.html', {'error': 'Credenciais inválidas'})
    return render(request, 'users/login.html')

def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']
        
        if password1 != password2:
            return render(request, 'users/register.html', {'error': 'As senhas não coincidem'})
        
        if CustomUser.objects.filter(username=username).exists():
            return render(request, 'users/register.html', {'error': 'Usuário já existe'})
        
        foto = None
        if 'foto' in request.FILES:
            foto = request.FILES['foto']
        
        user = CustomUser.objects.create_user(
            username=username,
            email=email,
            password=password1,
            foto=foto
        )
        login(request, user)
        return redirect('home')
    
    return render(request, 'users/register.html')

def logout_view(request):
    logout(request)
    return redirect('home')

@login_required
def profile_view(request):
    user = request.user
    books_added = Book.objects.filter(added_by=user)[:6]
    reviews = Review.objects.filter(reviwer=user).order_by('-criado_em')[:6]
    posts = Post.objects.filter(user=user).order_by('-criado_em')[:6]
    
    context = {
        'user': user,
        'books_added': books_added,
        'reviews': reviews,
        'posts': posts,
    }
    return render(request, 'users/profile.html', context)

