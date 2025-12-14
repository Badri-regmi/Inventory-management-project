from django.contrib import admin
from django.urls import path, include


from . views import *
urlpatterns = [
    path('signup/',signup_views, name='signup'),
    path('login/',login_view, name='login'),
    path('forget/',forget_password_view, name='forget'),
    path('reset/<str:token>/',reset_password_views,name='reset'),
    path('login/', logout_view, name='logout'),
]
