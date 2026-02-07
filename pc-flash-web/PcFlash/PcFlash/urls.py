from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Esto le dice a Django: "Todo lo que no sea admin, búscalo en core/urls.py"
    path('', include('core.urls')), 

    # Rutas de usuario (Login/Logout)
    path('login/', auth_views.LoginView.as_view(template_name='core/Login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)