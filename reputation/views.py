from django.shortcuts import render

# Create your views here.
from django.views.generic import TemplateView

# 1. Home Page
class IndexView(TemplateView):
    template_name = "reputation/index.html"

# 2. Dashboard Page
class DashboardView(TemplateView):
    template_name = "reputation/dashboard.html"

# 3. Project Detail Page
class ProjectDetailView(TemplateView):
    template_name = "reputation/project_detail.html"

# 4. Login Page
class LoginView(TemplateView):
    template_name = "reputation/login.html"