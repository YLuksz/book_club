from django.db import models
from users.models import CustomUser

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    description = models.TextField()
    cover_image = models.ImageField(upload_to='book_covers/', blank=True, null=True)
    added_by = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='books_added')
    
    def __str__(self):
        return self.title

class Review(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='reviews')
    reviwer = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='reviews_written')
    nota = models.IntegerField()
    comentario = models.TextField(blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    
