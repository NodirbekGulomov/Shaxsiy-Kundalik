from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from core.views import (
    UserSignupView,
    HomeView,
    KundalikListView,
    KundalikDetailView,
    KundalikCreateView,
    KundalikUpdateView,
    KundalikDeleteView,
)

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("register/", UserSignupView.as_view(), name="register"),
    path("login/", LoginView.as_view(template_name='login.html'), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("kundalik/", KundalikListView.as_view(), name="kundalik_list"),
    path("kundalik/<int:pk>/", KundalikDetailView.as_view(), name="kundalik_detail"),
    path("kundalik/yangi/", KundalikCreateView.as_view(), name="kundalik_create"),
    path("kundalik/<int:pk>/tahrirlash/", KundalikUpdateView.as_view(), name="kundalik_update"),
    path("kundalik/<int:pk>/ochirish/", KundalikDeleteView.as_view(), name="kundalik_delete"),
]
