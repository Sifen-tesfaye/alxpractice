from django.db import models

# Create your models here.
class Book (models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    summary = models.TextField(blank = True)
    isbn = models.CharField("ISBN", max_length=13, blank =True)
    created_at =models.DateTimeField(auto_now_add=True)
    favorite = models.BooleanField(default =False)
    
    class Meta:
        ordering = ['-created_at']
    def __str__(self):
        return f"{self.title} by {self.author} , ISBN : {self.isbn}"

    