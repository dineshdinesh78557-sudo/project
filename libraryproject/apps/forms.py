from django import forms
from .models import *

class BookFrom(forms.ModelForm):
    class Meta:
        model=Book
        fields="__all__"

class AuthorFrom(forms.ModelForm):
    class Meta:
        model=Author
        fields="__all__"

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = '__all__'


