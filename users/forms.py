from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm


class RussianUserCreationForm(UserCreationForm):
    class Meta:
        model = get_user_model()
        fields = ("username",)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["username"].label = "Имя пользователя"
        self.fields["username"].help_text = (
            "До 150 символов. Допустимы буквы, цифры " "и символы @/./+/-/_."
        )

        self.fields["password1"].label = "Пароль"
        self.fields["password1"].help_text = (
            "Не менее 8 символов. Не используй слишком "
            "простой пароль или пароль только из цифр."
        )

        self.fields["password2"].label = "Повтори пароль"
        self.fields["password2"].help_text = (
            "Введи тот же пароль ещё раз для подтверждения."
        )

        self.fields["password2"].error_messages[
            "password_mismatch"
        ] = "Пароли не совпадают. Проверь оба поля."
