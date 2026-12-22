from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views import (
    CategoryViewSet,
    DashboardStatsAPIView,
    MeAPIView,
    PriorityViewSet,
    ReportExportAPIView,
    StatusViewSet,
    TicketViewSet,
)

router = DefaultRouter()
router.register("tickets", TicketViewSet, basename="api-ticket")
router.register("categories", CategoryViewSet, basename="api-category")
router.register("priorities", PriorityViewSet, basename="api-priority")
router.register("statuses", StatusViewSet, basename="api-status")

urlpatterns = [
    path("", include(router.urls)),
    path("token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("auth/me/", MeAPIView.as_view(), name="api_me"),
    path("dashboard/stats/", DashboardStatsAPIView.as_view(), name="api_dashboard_stats"),
    path("reports/export/", ReportExportAPIView.as_view(), name="api_reports_export"),
    path("schema/", SpectacularAPIView.as_view(), name="schema"),
    path("docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
]
