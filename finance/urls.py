from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Dashboard & Transactions (CRUD)
    path('', views.dashboard, name='dashboard'),
    path('delete/<int:pk>/', views.delete_transaction, name='delete'),
    
    # Authentication (Login/Register)
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='finance/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]