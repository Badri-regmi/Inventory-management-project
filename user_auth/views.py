from django.shortcuts import render,redirect
from django.http import HttpResponse



# Create your views here.
from django.contrib.auth import authenticate, login, logout
from .models import CustomUser, PasswordResetRequest
from django.utils import timezone
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.utils.crypto import get_random_string

def signup_views(request):
    if request.method == 'POST':
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        email = request.POST['email']
        password = request.POST['password']
        role = request.POST.get('role')



        user = CustomUser.objects.create_user( 
            username=email,
            email=email,
            first_name = first_name,
            last_name = last_name,
            password = password,
        )
        
        if role == 'manager':
            user.is_manager = True
        elif role =='employee':
            user.is_employee = True
        elif role == 'admin':
            user.is_admin = True

        user.save()
        login(request, user)
        messages.success(request, 'Signup sucessful !')
        return redirect('login')
    return render(request,'auth/signup.html')
    
def login_view(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']

        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            messages.success(request,'login successful...!')
            if user.is_admin:
                return redirect('admin_dashboard')
            elif user.is_employee:
                return redirect('employee_dashboard')
            elif user.is_manager:
                return redirect('student_dashboard')
        else:
            messages.error(request,'Invalid user in your system')
            return redirect('login')
    return render(request,'auth/login.html')

def forget_password_view(request):
    if request.method == 'POST':
        email = request.POST['email']
        user = CustomUser.objects.filter(email=email).first()

        if user:
            token = get_random_string(128)
            reset_request = PasswordResetRequest.objects.create(user=user, email=email, token=token)
            reset_request.send_reset_email()
            messages.success(request,'Reset link sent to your email')
        else:
            messages.error(request,'email not found')
        return render(request,'auth/forget.html')
    
def reset_password_views(request, token) :
    reset_request = PasswordResetRequest.objects.filter(token=token).first()


    if not reset_request or not reset_request.is_vaild():
        messages.error(request,'Invalid or Expired reset link')
        return redirect('index')
    if request.method == 'POST':
        new_password = request.POST['new_password']
        reset_request.user.set_password(new_password)
        reset_request.user.save()
        messages.success(request,'password reset successful')
    return render(request,'auth/reset.html',{'token':token})
    
def logout_view(request):
    logout(request)
    messages.success(request,'logout successful')
    return redirect('index')






    


    
        

