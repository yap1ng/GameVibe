from django import forms
from .models import Article


class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ["title", "category", "description", "image", "content", "tags"]

        labels = {
            "title": "Название статьи",
            "category": "Категория",
            "description": "Краткое описание",
            "image": "Обложка статьи",
            "content": "Текст статьи",
            "tags": "Теги",
        }

        widgets = {
            "title": forms.TextInput(
                attrs={"placeholder": "Например, игры для уютных вечеров"}
            ),
            "category": forms.TextInput(
                attrs={"placeholder": "Например, Атмосферные игры"}
            ),
            "description": forms.Textarea(
                attrs={"rows": 3, "placeholder": "Кратко расскажи, о чём статья"}
            ),
            "content": forms.Textarea(
                attrs={
                    "rows": 20,
                    "id": "id_content",
                    "placeholder": "Напиши свою статью здесь...",
                }
            ),
            "tags": forms.CheckboxSelectMultiple(),
        }
