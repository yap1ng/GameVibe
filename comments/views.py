from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST
from .models import Comment
from .forms import CommentForm


@login_required
@require_POST
def add_comment(request, article_id):
    from articles.models import Article

    article = get_object_or_404(Article, id=article_id)
    form = CommentForm(request.POST)

    if form.is_valid():
        comment = form.save(commit=False)
        comment.article = article
        comment.author = request.user
        comment.save()

    return redirect("article_detail", article_id=article.pk)


@login_required
@require_POST
def delete_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)

    if comment.author != request.user and not request.user.is_staff:
        messages.error(request, "Нет прав для удаления комментария.")
        return redirect("article_detail", article_id=comment.article.pk)

    article_id = comment.article.pk
    comment.delete()

    return redirect("article_detail", article_id=article_id)
