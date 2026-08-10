# app_sell/models.py
from django.conf import settings
from django.db import models
from django.utils import timezone
from decimal import Decimal

User = settings.AUTH_USER_MODEL


class SellQuote(models.Model):
    METAL_CHOICES = (
        ("GOLD", "Gold"),
        ("SILVER", "Silver"),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    metal = models.CharField(max_length=10, choices=METAL_CHOICES)

    quote_id = models.CharField(max_length=100, unique=True)
    transaction_ref_no = models.CharField(max_length=100,unique=True)

    rate_per_gram = models.DecimalField(max_digits=12, decimal_places=4)

    requested_qty = models.DecimalField(max_digits=12, decimal_places=4)

    expires_at = models.DateTimeField()
    is_used = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def is_expired(self):
        return timezone.now() > self.expires_at

    def __str__(self):
        return f"{self.user} | {self.metal} | {self.quote_id}"

class SellTransaction(models.Model):
    STATUS_CHOICES = (
        ("SUCCESS", "Success"),
        ("FAILED", "Failed"),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    metal = models.CharField(max_length=10)

    quantity = models.DecimalField(max_digits=12, decimal_places=4)
    amount = models.DecimalField(max_digits=14, decimal_places=2)

    quote = models.OneToOneField(
        SellQuote, on_delete=models.PROTECT, related_name="transaction"
    )

    mmtc_txn_ref = models.CharField(max_length=120, blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"SELL {self.metal} {self.quantity}g | {self.status}"
