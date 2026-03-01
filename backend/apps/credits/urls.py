from django.urls import path

from .views import BillingSummaryView, CreditsSummaryView

urlpatterns = [
    path("summary/", CreditsSummaryView.as_view(), name="credits-summary"),
    path("billing-summary/", BillingSummaryView.as_view(), name="billing-summary"),
]
