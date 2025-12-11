from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from .models import CustomUser, Pet

@admin.register(CustomUser)
class CustomUserAdmin(DjangoUserAdmin):
    model = CustomUser
    list_display = ('email','username','first_name','last_name','role','is_staff')
    ordering = ('email',)
    search_fields = ('email','username')

@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ('id','name','type','owner','birth_date','created_at')
    list_filter = ('type',)
    search_fields = ('name',)
