from django.contrib import admin
from apps.models import *

# Register your models here.

admin.site.register(Book)
admin.site.register(Author)
admin.site.register(Category)
admin.site.register(BorrowBook)


