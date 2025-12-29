from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Основные
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('feed/', views.feed, name='feed'),
    path('membership/', views.membership, name='membership'),
    path('help/', views.help_center, name='help'),
    path('status/', views.status_page, name='status'),
    path('blog/', views.blog, name='blog'),
    path('privacy/', views.privacy, name='privacy'),

    # Личный кабинет (Новые)
    path('me/library/', views.library, name='library'),
    path('me/stories/', views.stories, name='stories'),
    path('me/stats/', views.stats, name='stats'),

    # Профиль и статьи
    path('profile/', views.profile, name='profile'),
    path('article/<int:pk>/', views.article_detail, name='article_detail'),
    path('article/<int:pk>/unlock/', views.unlock_article, name='unlock_article'),

    # Авторизация
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
]