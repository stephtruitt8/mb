from django.shortcuts import render

# Create your views here.

#views.py
class AboutPageView(TemplateView):
    template_name = 'pages/about.html'

class HomePageView(TemplateView):
    template_name = 'pages/home.html'
    


