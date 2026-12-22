import django_filters

from apps.tickets.models import Ticket


class TicketFilter(django_filters.FilterSet):
    status = django_filters.CharFilter(field_name="status__name", lookup_expr="iexact")
    priority_level = django_filters.NumberFilter(field_name="priority__level")

    class Meta:
        model = Ticket
        fields = ["status", "priority", "priority_level", "category", "assignee"]
