from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic.base import TemplateView
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView, DeleteView, UpdateView
from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied

from core.forms import KundalikForm, UserSignupForm
from core.models import Kundalik

User = get_user_model()


# Create your views here.
class UserSignupView(CreateView):
    model = User
    form_class = UserSignupForm
    template_name = "register.html"
    success_url = reverse_lazy("login")


class HomeView(LoginRequiredMixin, TemplateView):
    template_name = "index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        yozuvlar = Kundalik.objects.filter(muallif=self.request.user).order_by(
            "-yaratilgan_sana"
        )
        context["yozuvlar_soni"] = yozuvlar.count()
        context["songi_yozuvlar"] = yozuvlar[:5]
        return context


class KundalikListView(LoginRequiredMixin, ListView):
    model = Kundalik
    template_name = "kundalik-list.html"
    context_object_name = "kundaliklar"

    def get_queryset(self):
        return Kundalik.objects.filter(muallif=self.request.user).order_by("-yaratilgan_sana")


class KundalikDetailView(LoginRequiredMixin, DetailView):
    model = Kundalik
    template_name = "kundalik-detail.html"
    context_object_name = "kundalik"

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        if obj.muallif != self.request.user:
            raise PermissionDenied("Sizda ushbu kundalikni ko'rish ruxsati yo'q.")
        return obj


class KundalikCreateView(LoginRequiredMixin, CreateView):
    model = Kundalik
    form_class = KundalikForm
    template_name = "kundalik-create.html"
    success_url = reverse_lazy("kundalik_list")

    def form_valid(self, form):
        form.instance.muallif = self.request.user
        return super().form_valid(form)


class KundalikUpdateView(LoginRequiredMixin, UpdateView):
    model = Kundalik
    form_class = KundalikForm
    template_name = "kundalik-update.html"
    success_url = reverse_lazy("kundalik_list")

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        if obj.muallif != self.request.user:
            raise PermissionDenied("Sizda ushbu kundalikni tahrirlash ruxsati yo'q.")
        return obj


class KundalikDeleteView(LoginRequiredMixin, DeleteView):
    model = Kundalik
    template_name = "kundalik-confirm-delete.html"
    success_url = reverse_lazy("kundalik_list")

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        if obj.muallif != self.request.user:
            raise PermissionDenied("Sizda ushbu kundalikni o'chirish ruxsati yo'q.")
        return obj
