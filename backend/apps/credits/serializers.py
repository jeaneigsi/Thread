from rest_framework import serializers

from .models import CreditWallet, Plan


class PlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Plan
        fields = ("code", "name")


class CreditWalletSerializer(serializers.ModelSerializer):
    class Meta:
        model = CreditWallet
        fields = ("balance", "cycle_credits", "cycle_renews_at")
