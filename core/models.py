from django.db import models
from django.contrib.auth.models import User

class Article(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    # Добавляем это поле, чтобы forms.py не выдавал ошибку
    image = models.ImageField(upload_to='articles/', blank=True, null=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    
    # Эти поля нужны для ленты
    is_premium = models.BooleanField(default=False)
    price = models.IntegerField(default=0)
    subtitle = models.CharField(max_length=300, blank=True, null=True)
    
    CATEGORY_CHOICES = [
        ('tech', 'Technology'),
        ('design', 'Design'),
        ('culture', 'Culture'),
        ('politics', 'Politics'),
    ]
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, blank=True, null=True)

    def __str__(self):
        return self.title

class Purchase(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    article = models.ForeignKey(Article, on_delete=models.CASCADE)
    purchased_at = models.DateTimeField(auto_now_add=True)