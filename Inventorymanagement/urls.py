
from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    
    path('',include('admist.urls')),
    path('bill',include('Billing_app.urls')),
    path('user',include('user_auth.urls')),
   
]
