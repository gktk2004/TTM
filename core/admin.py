from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_by', 'status', 'deadline')
    list_filter = ('status', 'created_by', 'deadline')
    search_fields = ('title', 'description')
    list_editable = ('status', 'deadline')
    filter_horizontal = ('assigned_to',)

admin.site.register(User, UserAdmin)
