from django.contrib import admin
from .models import Machine, Usage


@admin.register(Machine)
class MachineAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name', 'description')


@admin.register(Usage)
class UsageAdmin(admin.ModelAdmin):
    list_display = ('machine', 'user_name', 'start_time', 'end_time', 'is_active')
    list_filter = ('is_active', 'machine')
    search_fields = ('user_name', 'machine__name')
    date_hierarchy = 'start_time'
