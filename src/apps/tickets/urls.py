from django.urls import path

from . import views

app_name = "tickets"

urlpatterns = [
    path("", views.TicketListView.as_view(), name="list"),
    path("dashboard/", views.DashboardView.as_view(), name="dashboard"),
    path("reports/export/", views.export_excel_view, name="export_excel"),
    path("tickets/new/", views.TicketCreateView.as_view(), name="create"),
    path("tickets/<int:pk>/", views.TicketDetailView.as_view(), name="detail"),
    path("tickets/<int:pk>/edit/", views.TicketUpdateView.as_view(), name="edit"),
    path("tickets/<int:pk>/delete/", views.TicketDeleteView.as_view(), name="delete"),
    path("tickets/<int:pk>/assign/", views.assign_ticket_view, name="assign"),
    path("tickets/<int:pk>/status/", views.change_status_view, name="change_status"),
    path("tickets/<int:pk>/comments/", views.add_comment, name="add_comment"),
    path("tickets/<int:pk>/attachments/", views.upload_attachment_view, name="upload_attachment"),
]
