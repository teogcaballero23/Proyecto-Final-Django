from django.urls import path
from .views import PrototipoListView, inicio, acerca_de_mi, PrototipoDetailView, PrototipoCreateView, PrototipoUpdateView, PrototipoDeleteView

urlpatterns = [
    path('', inicio, name='inicio'),
    path('pages/', PrototipoListView.as_view(), name='lista_prototipos'),
    path('pages/<int:pk>/', PrototipoDetailView.as_view(), name='detalle_prototipo'),
    path('about/', acerca_de_mi, name='about'),
    path('pages/nuevo/', PrototipoCreateView.as_view(), name='crear_prototipo'),
    path('pages/<int:pk>/editar/', PrototipoUpdateView.as_view(), name='editar_prototipo'),
    path('pages/<int:pk>/borrar/', PrototipoDeleteView.as_view(), name='borrar_prototipo'),
]