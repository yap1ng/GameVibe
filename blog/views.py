
from django.shortcuts import render, get_object_or_404
from django.db.models import Q

from articles.models import Article
from comments.forms import CommentForm
from articles.views import can_publish
from comments.models import Comment


def home(request):
    category = request.GET.get('category', '').strip()
    search_query = request.GET.get('q', '').strip()

    articles = Article.objects.all().order_by('-created_at')

    if category:
        articles = articles.filter(category=category)

    if search_query:
        articles = articles.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(content__icontains=search_query)
        )

    categories = (
        Article.objects
        .exclude(category='')
        .values_list('category', flat=True)
        .distinct()
    )

    return render(request, 'blog/index.html', {
        'can_publish': can_publish(request.user),
        'articles': articles,
        'categories': categories,
        'selected_category': category,
        'search_query': search_query,
    })


def catalog(request):
    category = request.GET.get('category', '').strip()
    search_query = request.GET.get('q', '').strip()

    articles = Article.objects.all().order_by('-created_at')

    if category:
        articles = articles.filter(category=category)

    if search_query:
        articles = articles.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(content__icontains=search_query)
        )

    categories = (
        Article.objects
        .exclude(category='')
        .values_list('category', flat=True)
        .distinct()
    )

    return render(request, 'blog/catalog.html', {
        'articles': articles,
        'categories': categories,
        'selected_category': category,
        'search_query': search_query,
    })


def collections(request):
    categories = (
        Article.objects
        .exclude(category='')
        .values_list('category', flat=True)
        .distinct()
    )

    return render(request, 'blog/collections.html', {
        'categories': categories,
    })


def about(request):
    return render(request, 'blog/about.html')


def article_detail(request, article_id):
    article = get_object_or_404(Article, id=article_id)

    return render(request, 'blog/article_detail.html', {
        'article': article,
        'comments': Comment.objects.filter(article=article),
        'comment_form': CommentForm(),
    })
