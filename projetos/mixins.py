from .forms import IntegranteFormSet
from django.db import transaction
from django.shortcuts import render, redirect
from django.urls import reverse
from django.contrib.auth.mixins import UserPassesTestMixin

class IntegranteFormSetMixin():
    def get_formset(self):
        if self.request.method == 'POST':
            return IntegranteFormSet(self.request.POST, instance=self.object)
        return IntegranteFormSet(instance=self.object)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["formset"] = self.get_formset()
        return context

    def form_valid(self, form):
        formset = self.get_formset()

        if not formset.is_valid():
            return self.form_invalid(form)

        with transaction.atomic():
            self.object = form.save()
            formset.instance = self.object
            formset.save()
            return redirect('projetos:detalhe', self.object.id)

class IsAutorMixin(UserPassesTestMixin):
    def test_func(self):
        return self.get_object().autor == self.request.user