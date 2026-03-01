from django.contrib import admin

from .models import CreditWallet, Plan

admin.site.register(Plan)
admin.site.register(CreditWallet)
