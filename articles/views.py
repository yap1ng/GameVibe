from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.exceptions import PermissionDenied
from django.views.decorators.http import require_POST
from .models import Article
from .forms import ArticleForm
from tags.models import Tag


def can_publish(user):
    return user.is_authenticated and (
        user.is_staff or user.groups.filter(name="Authors").exists()
    )


@login_required
def create_article(request):
    if not can_publish(request.user):
        raise PermissionDenied

    if request.method == "POST":
        form = ArticleForm(request.POST, request.FILES)

        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.save()
            messages.success(request, "Статья опубликована!")
            return redirect("article_detail", article_id=article.pk)
    else:
        form = ArticleForm()

    return render(
        request,
        "blog/create_article.html",
        {
            "form": form,
            "page_title": "Новая статья",
            "button_text": "Опубликовать",
        },
    )


@login_required
def edit_article(request, article_id):
    article = get_object_or_404(Article, id=article_id)

    if not can_publish(request.user):
        messages.error(request, "Редактировать статьи могут только авторы.")
        return redirect("article_detail", article_id=article.pk)

    if article.author != request.user and not request.user.is_staff:
        messages.error(request, "У тебя нет прав для изменения этой статьи.")
        return redirect("article_detail", article_id=article.pk)

    if request.method == "POST":
        form = ArticleForm(request.POST, request.FILES, instance=article)

        if form.is_valid():
            form.save()
            messages.success(request, "Статья обновлена!")
            return redirect("article_detail", article_id=article.pk)
    else:
        form = ArticleForm(instance=article)

    return render(
        request,
        "blog/create_article.html",
        {
            "form": form,
            "page_title": "Редактирование статьи",
            "button_text": "Сохранить изменения",
        },
    )


@login_required
@require_POST
def delete_article(request, article_id):
    article = get_object_or_404(Article, id=article_id)

    if not can_publish(request.user):
        messages.error(request, "Удалять статьи могут только авторы.")
        return redirect("article_detail", article_id=article.pk)

    if article.author != request.user and not request.user.is_staff:
        messages.error(request, "У тебя нет прав для удаления этой статьи.")
        return redirect("article_detail", article_id=article.pk)

    article.delete()
    messages.success(request, "Статья удалена.")
    return redirect("home")


@login_required
@require_POST
def toggle_like(request, article_id):
    article = get_object_or_404(Article, id=article_id)

    if article.likes.filter(id=request.user.id).exists():
        article.likes.remove(request.user)
    else:
        article.likes.add(request.user)

    return redirect("article_detail", article_id=article.pk)


@login_required
@require_POST
def toggle_saved(request, article_id):
    article = get_object_or_404(Article, id=article_id)

    if article.saved_by.filter(id=request.user.id).exists():
        article.saved_by.remove(request.user)
        messages.success(request, "Статья удалена из избранного.")
    else:
        article.saved_by.add(request.user)
        messages.success(request, "Статья сохранена в избранное.")

    return redirect("article_detail", article_id=article.pk)


@login_required
def saved_articles(request):
    articles = request.user.saved_articles.all()

    return render(
        request,
        "blog/saved_articles.html",
        {
            "articles": articles,
        },
    )




def articles_by_tag(request, tag_id):
    tag = get_object_or_404(Tag, pk=tag_id)
    articles = Article.objects.filter(tags=tag)

    return render(request, 'blog/index.html', {
        'articles': articles,
        'selected_tag': tag,
        'categories': Article.objects.values_list(
            'category', flat=True
        ).distinct(),
        'search_query': '',
        'can_publish': can_publish(request.user),
    })