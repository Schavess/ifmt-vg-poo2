from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    # TODO 6: inclua as rotas do app: path("", include("loja.urls")),
]
