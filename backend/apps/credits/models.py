import uuid

from django.db import models

from apps.workspaces.models import Workspace


class Plan(models.Model):
    code = models.CharField(primary_key=True, max_length=64)
    name = models.CharField(max_length=128)
    description = models.TextField(blank=True)
    monthly_credits = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=100)

    class Meta:
        ordering = ("sort_order", "name")

    def __str__(self):
        return self.name


class CreditWallet(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    workspace = models.OneToOneField(
        Workspace,
        on_delete=models.CASCADE,
        related_name="wallet",
    )
    plan = models.ForeignKey(
        Plan,
        on_delete=models.PROTECT,
        related_name="wallets",
    )
    balance = models.PositiveIntegerField(default=0)
    cycle_credits = models.PositiveIntegerField(default=0)
    cycle_renews_at = models.DateTimeField()
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.workspace.name}: {self.balance} credits"
