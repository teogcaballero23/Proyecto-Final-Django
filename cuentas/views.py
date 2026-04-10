from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth import login, authenticate
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import PasswordChangeView
from django.views.generic import TemplateView, UpdateView
from django.urls import reverse_lazy
from .models import PerfilMecanico

def login_request(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            usuario = form.cleaned_data.get('username')
            contrasenia = form.cleaned_data.get('password')
            user = authenticate(username=usuario, password=contrasenia)
            if user is not None:
                login(request, user)
                return redirect('inicio') 
    else:
        form = AuthenticationForm()
    return render(request, 'cuentas/login.html', {'form': form})

def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save() 
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'cuentas/registro.html', {'form': form})


class PerfilUsuario(LoginRequiredMixin, TemplateView):
    template_name = 'cuentas/perfil.html'

class EditarPerfil(LoginRequiredMixin, UpdateView):
    model = PerfilMecanico
    template_name = 'cuentas/editar_perfil.html'
    fields = ['avatar', 'biografia', 'fecha_nacimiento']
    success_url = reverse_lazy('perfil')

    def get_object(self):
        perfil, creado = PerfilMecanico.objects.get_or_create(user=self.request.user)
        return perfil

class CambiarPassword(LoginRequiredMixin, PasswordChangeView):
    template_name = 'cuentas/cambiar_password.html'
    success_url = reverse_lazy('perfil')