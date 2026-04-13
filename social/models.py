from django.db import models
from users.models import CustomUser
from books.models import Book

class Post(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='posts')
    book = models.ForeignKey(Book, on_delete=models.SET_NULL, null=True, blank=True, related_name='posts')
    content = models.TextField()
    criado_em = models.DateTimeField(auto_now_add=True)

class Comment(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='comments')
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    texto = models.TextField()
    criado_em = models.DateTimeField(auto_now_add=True)
    
class Seguidores(models.Model):
    seguidor = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='seguidor')
    seguindo = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='seguindo')
    