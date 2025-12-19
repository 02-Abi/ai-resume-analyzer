from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Resume

@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ('user', 'score')
    search_fields = ('user__username',)
