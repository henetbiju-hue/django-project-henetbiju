from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('student-dashboard/', views.student_dashboard, name='student_dashboard'),
    path("profile/", views.profile, name="profile"),
    path("payment-history/", views.payment_history, name="payment_history"),
]