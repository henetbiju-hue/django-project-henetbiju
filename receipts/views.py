
from django.shortcuts import render
from .models import Receipt

def receipt_list(request):
    receipts = Receipt.objects.all()
    return render(request, 'receipt_list.html', {'receipts': receipts})

