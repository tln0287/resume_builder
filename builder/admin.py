from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Resume

@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'full_name', 'created_at')
    list_filter = ('created_at', 'template')
    search_fields = ('title', 'full_name', 'user__username')