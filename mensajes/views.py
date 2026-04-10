from django.shortcuts import render
from django.views.generic import ListView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Mensaje

class BandejaEntrada(LoginRequiredMixin, ListView):
    model = Mensaje
    template_name = 'mensajes/bandeja.html'
    context_object_name = 'mensajes'

    def get_queryset(self):
        return Mensaje.objects.filter(destinatario=self.request.user)

class EnviarMensaje(LoginRequiredMixin, CreateView):
    model = Mensaje
    template_name = 'mensajes/enviar_mensaje.html'
    fields = ['destinatario', 'contenido'] 
    success_url = reverse_lazy('bandeja_entrada')

    def form_valid(self, form):
        form.instance.remitente = self.request.user
        return super().form_valid(form)
    
class MensajesEnviados(LoginRequiredMixin, ListView):
    model = Mensaje
    template_name = 'mensajes/enviados.html'
    context_object_name = 'mensajes'

    def get_queryset(self):
        return Mensaje.objects.filter(remitente=self.request.user)