
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from college.models import Department, Course, Semester
from fees.models import FeeStructure
from payments.models import Payment
from receipts.models import Receipt

User = get_user_model()

@login_required
def admin_dashboard(request):
    context = {
        'students': User.objects.count(),
        'departments': Department.objects.count(),
        'courses': Course.objects.count(),
        'semesters': Semester.objects.count(),
        'fees': FeeStructure.objects.count(),
        'payments': Payment.objects.count(),
        'receipts': Receipt.objects.count(),
    }

    return render(request, 'admin_dashboard.html', context)

