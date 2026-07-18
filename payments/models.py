
from django.db import models
from django.conf import settings
from fees.models import FeeStructure

class Payment(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    fee_structure = models.ForeignKey(
        FeeStructure,
        on_delete=models.CASCADE
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateTimeField(auto_now_add=True)

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Success', 'Success'),
        ('Failed', 'Failed'),
    ]

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    transaction_id = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return f"{self.student.username} - {self.transaction_id}"
