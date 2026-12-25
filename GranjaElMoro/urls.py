"""
URL configuration for GranjaElMoro project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import include, path
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path("admin/", admin.site.urls),
    path("ResumenGral/", include("ResumenGral.urls")),
    path("Cobranzas/", include("Cobranzas.urls")),
    path("Costos/", include("Costos.urls")),
    path("Resultados/", include("Resultados.urls")),
    path("Electricidad/", include("Electricidad.urls")),
    path("Gas/", include("Gas.urls")),
    path("Repartos/", include("Repartos.urls")),
    path("Aportes/", include("Aportes.urls")),
    path("autenticacion/", include("autenticacion.urls")),
    path("Postulantes/", include("Postulantes.urls")),
    path("", include("Crianzas.urls")),
]
