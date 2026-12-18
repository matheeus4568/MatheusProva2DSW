from django.shortcuts import get_object_or_404, render
from django.urls import reverse, reverse_lazy
from django.views.generic import ListView, DeleteView, DetailView, UpdateView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Projeto
from .mixins import IntegranteFormSetMixin
from .forms import ProjetoForm


class ProjetoListView(ListView):
    model = Projeto
    template_name = 'projetos/index.html'
    context_object_name = 'projetos'


class ProjetoDetailView(DetailView):
    model = Projeto
    template_name = 'projetos/projeto_detail.html'
    context_object_name = 'projeto'
    pk_url_kwarg = 'id'


class ProjetoCreateView(LoginRequiredMixin, IntegranteFormSetMixin, CreateView):
    model = Projeto
    form_class = ProjetoForm
    template_name = 'projetos/projeto_form.html'
    pk_url_kwarg = 'id'

    def form_valid(self, form):
        form.instance.autor = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('projetos:detalhe', kwargs={'id': self.object.id})


class ProjetoUpdateView(LoginRequiredMixin, IntegranteFormSetMixin, UpdateView):
    model = Projeto
    form_class = ProjetoForm
    template_name = 'projetos/projeto_form.html'
    pk_url_kwarg = 'id'

    def get_success_url(self):
        return reverse('projetos:detalhe', kwargs={'id': self.object.id})


class ProjetoDeleteView(LoginRequiredMixin, DeleteView):
    model = Projeto
    template_name = 'projetos/projeto_confirm_delete.html'
    success_url = reverse_lazy('projetos:index')
    pk_url_kwarg = 'id'
    