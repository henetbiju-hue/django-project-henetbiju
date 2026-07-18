
from django.shortcuts import render
from .models import FeeStructure

def fee_list(request):
    fees = FeeStructure.objects.all()
    return render(request, 'fee_list.html', {'fees': fees})

