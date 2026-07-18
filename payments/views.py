
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import PaymentForm
from receipts.models import Receipt
import uuid

@login_required
def make_payment(request):
    if request.method == 'POST':
        form = PaymentForm(request.POST)

        if form.is_valid():
            payment = form.save(commit=False)
            payment.student = request.user
            payment.status = "Success"
            payment.transaction_id = "TXN" + str(payment.student.id) + str(payment.amount)

            
            payment.save()

        
            Receipt.objects.create(
                payment=payment,
                receipt_number=str(uuid.uuid4())[:8]
            )

            return redirect('payment_success')

    else:
        form = PaymentForm()

    return render(request, 'payment.html', {'form': form})


def payment_success(request):
    return render(request, 'payment_success.html')