from django import forms
from django.contrib.auth.forms import UserCreationForm

from core.models import CustomUser, Kundalik


class UserSignupForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = [
            "first_name",
            "last_name",
            "username",
            "email",
        ]


class KundalikForm(forms.ModelForm):
    class Meta:
        model = Kundalik
        fields = [
            "sarlavha",
            "matn",
            "kayfiyat",
            "muhim",
        ]
