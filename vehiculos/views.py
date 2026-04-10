from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Prototipo
from django.shortcuts import render
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin 
from django.db.models import Q

class PrototipoListView(ListView):
    model = Prototipo
    template_name = 'vehiculos/lista_prototipos.html'
    context_object_name = 'prototipos'

    def get_queryset(self):
        queryset = super().get_queryset()
        
        busqueda = self.request.GET.get('q')
        
        if busqueda:
            queryset = queryset.filter(Q(titulo__icontains=busqueda))
        return queryset

def inicio(request):
    return render(request, 'vehiculos/inicio.html')

def acerca_de_mi(request):
    return render(request, 'vehiculos/about.html')

class PrototipoDetailView(DetailView):
    model = Prototipo
    template_name = 'vehiculos/detalle_prototipo.html'
    context_object_name = 'auto'

class PrototipoCreateView(LoginRequiredMixin, CreateView):
    model = Prototipo
    template_name = 'vehiculos/prototipo_form.html'
    fields = ['titulo', 'descripcion', 'imagen'] 
    success_url = reverse_lazy('lista_prototipos') 
    
    def form_valid(self, form):
        form.instance.creador = self.request.user
        return super().form_valid(form)

class PrototipoUpdateView(LoginRequiredMixin, UpdateView):
    model = Prototipo
    template_name = 'vehiculos/prototipo_form.html' 
    fields = ['titulo', 'descripcion', 'imagen']
    success_url = reverse_lazy('lista_prototipos')

class PrototipoDeleteView(LoginRequiredMixin, DeleteView):
    model = Prototipo
    template_name = 'vehiculos/prototipo_confirm_delete.html'
    success_url = reverse_lazy('lista_prototipos')