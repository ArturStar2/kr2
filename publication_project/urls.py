from django.contrib import admin
from django.urls import path
from publication_pril import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index)
]
