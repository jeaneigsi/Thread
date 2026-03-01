from django.urls import path

from .views import AppBootstrapView, HealthCheckView

urlpatterns = [
    path("health/", HealthCheckView.as_view(), name="health"),
    path("app/bootstrap/", AppBootstrapView.as_view(), name="app-bootstrap"),
]
