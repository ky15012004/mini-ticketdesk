from django.conf import settings
from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "ticketdesk.app"
admin.site.site_title = "Mini TicketDesk Admin"
admin.site.index_title = "Bảng điều khiển Quản trị Hệ thống"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("django.contrib.auth.urls")),
    path("api/", include("apps.tickets.api.urls")),
    path("", include("apps.tickets.urls")),
]

if settings.DEBUG and "debug_toolbar" in settings.INSTALLED_APPS:
    urlpatterns = [
        path("__debug__/", include("debug_toolbar.urls")),
        *urlpatterns,
    ]
