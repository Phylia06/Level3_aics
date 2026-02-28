from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    published_date = models.DateField()
    price = models.DecimalField(max_digits=6, decimal_places=2, null = True, blank = True)

def __str__(self):
    return self.title

def get_book_info(self):
    return f"{self.title} by {self.author}"