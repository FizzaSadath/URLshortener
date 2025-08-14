from django.contrib import admin
from django.urls import path
from . import views  # your app views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('<str:code>/', views.redirect_to_original, name='redirect_to_original'),
]
