from django.shortcuts import render
from django.http import HttpResponse

def index_page(request):
    return render(request, 'index.html')

def admin_dashboard(request):
    return render(request,'admin_dashboard.html')


