from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("", include("real_estate.urls")),
    path("admin/", admin.site.urls),
]
