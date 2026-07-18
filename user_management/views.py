
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from .forms import RegistrationForm, LoginForm
from payments.models import Payment
from receipts.models import Receipt
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request, 'home.html')
def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('student_dashboard')
        else:
            print(form.errors)   

    else:
        form = RegistrationForm()

    return render(request, 'register.html', {'form': form})
def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('student_dashboard')
    else:
        form = LoginForm()

    return render(request, 'login.html', {'form': form})
def user_logout(request):
    logout(request)
    return redirect('home')
@login_required
def student_dashboard(request):
    payments = Payment.objects.filter(student=request.user)
    receipts = Receipt.objects.filter(payment__student=request.user)

    context = {
        'payments': payments,
        'receipts': receipts,
    }

    return render(request, 'student_dashboard.html', context)
def profile(request):
    return render(request, 'profile.html')

def payment_history(request):
    return render(request, 'payment_history.html')

def payment_history(request):
    payments = Payment.objects.filter(student=request.user)

    return render(request, 'payment_history.html', {
        'payments': payments
    })
