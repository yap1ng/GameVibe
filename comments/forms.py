from django import forms
from .models import Comment

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["content"]

        labels = {
            "content": "Твой комментарий",
        }

        widgets = {
            "content": forms.Textarea(
                attrs={"rows": 3, "placeholder": "Напиши, что думаешь об этой игре..."}
            ),
        }
