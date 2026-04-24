from django.views import generic
from . import forms
from . import models
from django.urls import reverse,reverse_lazy
# Create your views here.

class Index(generic.TemplateView):
    template_name = 'first_app/index.html'


class InserirFunc(generic.CreateView):
    form_class = forms.FuncForm
    template_name = 'first_app/inserirfunc.html'
    success_url = reverse_lazy('index')

    def form_valid(self,form):
        form.save()
        return super().form_valid(form)

    def get_absolute_url(self):
        return reverse('index')

class InserirDep(generic.CreateView):
    form_class = forms.DepForm
    template_name = 'first_app/inserirdep.html'
    success_url = reverse_lazy('index')

    def form_valid(self,form):
        form.save()
        return super().form_valid(form)

    def get_absolute_url(self):
        return reverse('index')

class InserirProj(generic.CreateView):
    form_class = forms.ProjForm
    template_name = 'first_app/inserirproj.html'
    success_url = reverse_lazy('index')

    def form_valid(self,form):
        form.save()
        return super().form_valid(form)

    def get_absolute_url(self):
        return reverse('index')

class InserirDepen(generic.CreateView):
    form_class = forms.DepenForm
    template_name = 'first_app/inserirdepen.html'
    success_url = reverse_lazy('index')

    def form_valid(self,form):
        form.save()
        return super().form_valid(form)

    def get_absolute_url(self):
        return reverse('index')

class AtualizarFunc(generic.UpdateView):
    model = models.func
    fields = '__all__'
    template_name = 'first_app/atualizarfunc.html'
    success_url = reverse_lazy('index')

class SelecionarFunc(generic.ListView):
    model = models.func
    success_url = reverse_lazy('index')

class AtualizarDep(generic.UpdateView):
    model = models.departamento
    fields = '__all__'
    template_name = 'first_app/atualizardep.html'
    success_url = reverse_lazy('index')

class SelecionarDep(generic.ListView):
    model = models.departamento
    success_url = reverse_lazy('index')

class AtualizarProj(generic.UpdateView):
    model = models.projeto
    fields = '__all__'
    template_name = 'first_app/atualizarproj.html'
    success_url = reverse_lazy('index')

class SelecionarProj(generic.ListView):
    model = models.projeto
    success_url = reverse_lazy('index')

class DeletarFunc(generic.ListView):
    model = models.func
    template_name = 'first_app/deletarfunc.html'
    success_url = reverse_lazy('index')

class DeletarFunc2(generic.DeleteView):
    model = models.func
    select_related = ('pk')
    success_url = reverse_lazy('index')

    def delete(self,*args,**kwargs):
        return super().delete(*args,**kwargs)

class DeletarDep(generic.ListView):
    model = models.departamento
    template_name = 'first_app/deletardep.html'
    success_url = reverse_lazy('index')

class DeletarDep2(generic.DeleteView):
    model = models.departamento
    select_related = ('pk')
    success_url = reverse_lazy('index')

    def delete(self,*args,**kwargs):
        return super().delete(*args,**kwargs)

class DeletarProj(generic.ListView):
    model = models.projeto
    template_name = 'first_app/deletarproj.html'
    success_url = reverse_lazy('index')

class DeletarProj2(generic.DeleteView):
    model = models.projeto
    select_related = ('pk')
    success_url = reverse_lazy('index')

    def delete(self,*args,**kwargs):
        return super().delete(*args,**kwargs)

class ConsultarFunc(generic.ListView):
    model = models.func
    template_name = 'first_app/consultarfunc.html'
    success_url = reverse_lazy('index')

class ResultadoFunc(generic.DetailView):
    model = models.func
    select_related = ('pk')

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset

class ConsultarDep(generic.ListView):
    model = models.departamento
    template_name = 'first_app/consultardep.html'
    success_url = reverse_lazy('index')

class ResultadoDep(generic.DetailView):
    model = models.departamento
    select_related = ('pk')

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset

class ConsultarProj(generic.ListView):
    model = models.projeto
    template_name = 'first_app/consultarproj.html'
    success_url = reverse_lazy('index')

class ResultadoProj(generic.DetailView):
    model = models.projeto
    select_related = ('pk')

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset
