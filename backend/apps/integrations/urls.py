from django.urls import path

from .views import XCallbackView, XConnectView, XDisconnectView, XResyncView, XStatusView

urlpatterns = [
    path("x/status/", XStatusView.as_view(), name="x-status"),
    path("x/connect/", XConnectView.as_view(), name="x-connect"),
    path("x/callback/", XCallbackView.as_view(), name="x-callback"),
    path("x/disconnect/", XDisconnectView.as_view(), name="x-disconnect"),
    path("x/resync/", XResyncView.as_view(), name="x-resync"),
]

