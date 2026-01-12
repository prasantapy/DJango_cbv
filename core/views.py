from django.shortcuts import render
from django.views import View
from django.http import HttpResponse
from core.models import  student_registions
from django.views.generic import TemplateView,CreateView,UpdateView
class my_view(View):
    def get(self,request):
        return  HttpResponse(" <h1> Hello Sunny Ma'am </h1> ")
    
class my_template_view(TemplateView):
    template_name = 'index.html'
class my_create_view(CreateView):
    model= student_registions
    fields ="__all__"
    success_url="/create/"

class my_update_view(UpdateView):
    model=student_registions
    fields="__all__"
    success_url="/update/"