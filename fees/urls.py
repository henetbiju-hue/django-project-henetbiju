from django.urls import path
from . import views

urlpatterns = [
    path('fees/', views.fee_list, name='fee_list'),
    path("fee-list/", views.fee_list, name="fee_list"),
]