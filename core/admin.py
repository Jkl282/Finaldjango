from django.contrib import admin
# Импортируем ваши модели. Если Purchase нет, уберите его из импорта
from .models import Article 

# УДАЛИТЕ ИЛИ ЗАКОММЕНТИРУЙТЕ СТРОКИ НИЖЕ, ОНИ ВЫЗЫВАЮТ ОШИБКУ:
# from django.contrib.auth.models import User
# from django.contrib.auth.admin import UserAdmin
# admin.site.register(User, UserAdmin) <--- Вот эта строка ломала всё

# Вместо этого регистрируем ваши модели:
admin.site.register(Article)

# Если у вас есть модель Purchase, раскомментируйте строку ниже:
# admin.site.register(Purchase)