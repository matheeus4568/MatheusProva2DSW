from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

from . import views

app_name = "contas"


urlpatterns = [
    path("contas/login", LoginView.as_view(
        template_name = 'contas/login.html',
        redirect_authenticated_user=True
    ), name="login"),
    path('contas/logout', LogoutView.as_view(), name='logout'),
    path('contas/cadastro', views.SignUpView.as_view(), name='cadastro')
    ]