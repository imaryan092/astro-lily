from django.contrib import admin
from .models import Customer, BirthProfile


class BirthProfileInline(admin.TabularInline):
    model = BirthProfile
    extra = 1


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone_number', 'gender', 'created_at')
    search_fields = ('full_name', 'email', 'phone_number')
    inlines = [BirthProfileInline]


@admin.register(BirthProfile)
class BirthProfileAdmin(admin.ModelAdmin):
    list_display = ('customer', 'date_of_birth', 'time_of_birth', 'birth_city', 'birth_country')
    search_fields = ('customer__full_name', 'birth_city', 'birth_country')
