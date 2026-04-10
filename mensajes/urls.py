from django.urls import path
from .views import BandejaEntrada, EnviarMensaje, MensajesEnviados

urlpatterns = [
    path('', BandejaEntrada.as_view(), name='bandeja_entrada'),
    path('nuevo/', EnviarMensaje.as_view(), name='enviar_mensaje'),
    path('enviados/', MensajesEnviados.as_view(), name='mensajes_enviados'),
]