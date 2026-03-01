from django.contrib import admin

from .models import XConnection, XOAuthState

admin.site.register(XConnection)
admin.site.register(XOAuthState)

