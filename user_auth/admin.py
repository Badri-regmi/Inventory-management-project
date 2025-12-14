from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DefaultUserAdmin
from .models import CustomUser

# Register your models here.
class customUserAdmin(DefaultUserAdmin):
    fieldsets=(
        (None, {'fields':('username','password')}),
        ('Personal info',{'fields':('first_name','last_name','email')}),
        ('role',{'fields':('is_employee','is_manager','is_admin')}),
        ('Permissions',{'fields':('is_active','is_staff', 'is_superuser','groups','user_permissions')}),
    )
add_fieldsets = (
        (None, {
            'classes':('wide',),
            'fields':('username', 'email', 'password1', 'password2', 'is_authenticated', 'is_employee', 'is_manager', 'is_admin')} 
            ),
        )
list_display =('username', 'email', 'first_name', 'last_name', 'is_employee', 'is_manager', 'is_admin', 'is_staff','is_superuser', 'is_authenticated')


list_filter =('is_employee','is_admin','is_staff', 'is_manager', 'is_authenticated', 'is_superuser')

def get_queryset(self, request):
    queryset =super().get_queryset(request)
    if request.user.is_superuser:
        return queryset
    return queryset.filter(is_superuser=False)

admin.site.register(CustomUser, customUserAdmin)
     

     
     
     
     
    
