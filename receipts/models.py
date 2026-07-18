
from django.db import models
from payments.models import Payment

class Receipt(models.Model):
    payment = models.OneToOneField(
        Payment,
        on_delete=models.CASCADE
    )
    receipt_number = models.CharField(max_length=50, unique=True)
    generated_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.receipt_number

