from django.db import models
from django.contrib.auth.models import AbstractUser


# Create your models here.
class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)


class Kundalik(models.Model):
    KAYFIYAT_CHOICES = [
        ("xursand", "Xursand"),
        ("oddiy", "Oddiy"),
        ("xafa", "Xafa"),
    ]

    sarlavha = models.CharField(max_length=200)
    matn = models.TextField()
    kayfiyat = models.CharField(max_length=10)
    muhim = models.BooleanField()
    muallif = models.ForeignKey(
        CustomUser, on_delete=models.CASCADE, related_name="kundaliklar"
    )
    yaratilgan_sana = models.DateField(auto_now_add=True)
