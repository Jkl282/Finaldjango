from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Article

class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email')

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        # Только заголовок и текст, чтобы работало 100%
        fields = ['title', 'content']