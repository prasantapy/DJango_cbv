from django.contrib import admin
from core.models import student_registions
@admin.register(student_registions)
class admin_model(admin.ModelAdmin):
    list_display =['name','age','email','gender']