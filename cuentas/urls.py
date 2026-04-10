from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import login_request, registro, PerfilUsuario, EditarPerfil, CambiarPassword

urlpatterns = [
    path('login/', login_request, name='login'),
    path('registro/', registro, name='registro'),
    path('logout/', LogoutView.as_view(template_name='cuentas/logout.html'), name='logout'),
    path('perfil/', PerfilUsuario.as_view(), name='perfil'),
    path('perfil/editar/', EditarPerfil.as_view(), name='editar_perfil'),
    path('perfil/password/', CambiarPassword.as_view(), name='cambiar_password'),
]