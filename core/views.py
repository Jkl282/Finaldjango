from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import AuthenticationForm
from .models import Article, Purchase
from .forms import SignUpForm, ArticleForm

def index(request):
    return render(request, 'core/index.html')

def about(request):
    return render(request, 'core/about.html')

@login_required(login_url='login')
def feed(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.save()
            return redirect('feed')
    else:
        form = ArticleForm()

    articles = Article.objects.all().order_by('-created_at')
    return render(request, 'core/feed.html', {'articles': articles, 'form': form})

def membership(request):
    return render(request, 'core/membership.html')

def help_center(request):
    return render(request, 'core/help.html')

def status_page(request):
    return render(request, 'core/status.html', {'days': range(1, 32)})

def signup(request):
    if request.user.is_authenticated:
        return redirect('feed')
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('feed')
    else:
        form = SignUpForm()
    return render(request, 'registration/signup.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('feed')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('feed')
    else:
        form = AuthenticationForm()
    return render(request, 'registration/login.html', {'form': form})

@login_required
def profile(request):
    try:
        purchases = Purchase.objects.filter(user=request.user)
    except:
        purchases = []
    return render(request, 'core/profile.html', {'purchases': purchases})

def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk)
    return render(request, 'core/article_detail.html', {'article': article, 'has_access': True})

def blog(request):
    return render(request, 'core/blog.html')

def privacy(request):
    return render(request, 'core/privacy.html')

@login_required
def unlock_article(request, pk):
    return redirect('article_detail', pk=pk)

@login_required
def library(request):
    return render(request, 'core/library.html')

@login_required
def stories(request):
    return render(request, 'core/stories.html')

@login_required
def stats(request):
    return render(request, 'core/stats.html')