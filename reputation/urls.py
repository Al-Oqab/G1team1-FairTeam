from django.urls import path
from . import views

urlpatterns = [
    # Home page
    path('', views.IndexView.as_view(), name='index'),

    # User dashboard for reputation score
    path('dashboard/', views.DashboardView.as_view(), name='dashboard'),

    # Project details page
    path('project/', views.ProjectDetailView.as_view(), name='project_detail'),

    # Login page
    path('login/', views.LoginView.as_view(), name='login'),
]