from django.urls import path
from . import views

urlpatterns = [
    path('receipts/', views.receipt_list, name='receipt_list'),
    path("receipt-list/", views.receipt_list, name="receipt_list"),
]