from django.views.generic import CreateView
from .forms import CustomUserCreationForm
from django.contrib.auth import get_user_model
from django.urls import reverse_lazy


class SignUpView(CreateView):
    model = get_user_model()
    template_name = "signup.html"
    form_class = CustomUserCreationForm
    success_url = reverse_lazy("login")
