from django.urls import path

from . import views

app_name = "projetos"

urlpatterns = [
    path("", views.ProjetoListView.as_view(), name="index"),
    path("<int:id>/", views.ProjetoDetailView.as_view(), name="detalhe"),
    path("novo/", views.ProjetoCreateView.as_view(), name="criar"),
    path("<int:id>/editar/", views.ProjetoUpdateView.as_view(), name="editar"),
    path("<int:id>/excluir/", views.ProjetoDeleteView.as_view(), name="excluir"),
]
