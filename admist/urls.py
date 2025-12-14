from django.contrib import admin
from django.urls import path, include

from . import views
urlpatterns = [
    path('', views.index_page, name='index'),
    path('admin_dashboard', views.admin_dashboard, name='admin_dashboard'),
]

