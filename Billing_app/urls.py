from django.contrib import admin
from django.urls import path, include

from . import views
urlpatterns = [
    path('', views.pay, name='topay'),
    path('display_topay/', views.display_topay, name='pay_show'),
    path('Truck_freight', views.Truck_freight, name='Truck_freight'),
    path('Other', views.Other, name='Other'),
    path('billingreport', views.billing_report, name='fin_info'),
    path('delete/<int:id>/', views.delete_info, name='Delete_data'),
    path('update_bill_app/<int:id>/', views.update_bill, name='update_bill'),
    
 

]
