from django.db import models
from django.contrib.auth.models import User 

# Create your models here.
class Category(models.Model):
    category_name = models.CharField(max_length=100, unique=True)
    description = models.TextField()

    def __str__(self):
        return self.category_name

class Author(models.Model):
    name = models.CharField(max_length=150)
    bio = models.TextField()

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=200)
    author_name = models.ForeignKey(Author,on_delete=models.CASCADE,null=True)
    quantity = models.PositiveIntegerField()
    is_available = models.BooleanField(default=True)
    category_name = models.ForeignKey(Category,on_delete=models.CASCADE,null=True)
    image = models.ImageField(upload_to="book_images",null=True)
    description = models.TextField(max_length=500, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
#borrow books: user,book,borrow_date, return_Date
import datetime


class BorrowBook(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)

    
    borrow_date = models.DateField(default=datetime.date.today)
    due_date = models.DateField()

    return_date = models.DateField(null=True, blank=True)
    is_returned = models.BooleanField(default=False)
    fine_amount = models.DecimalField(max_digits=6, decimal_places=2, default=0.00)
    fine_paid = models.BooleanField(default=False)


    def __str__(self):
        return f"{self.user.username}---{self.book.title}"
