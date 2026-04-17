from django.urls import path

from PrinceFound import settings
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('cadastrar/', views.cadastrar_produto, name='cadastrar_produto'),
    path('excluir/<int:id>/', views.excluir_produto, name='excluir_produto'),
    path('editar/<int:id>/', views.editar_produto, name='editar_produto'),
    path('dicas/', views.dicas, name='dicas'),
]
if settings.DEBUG:
 urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

