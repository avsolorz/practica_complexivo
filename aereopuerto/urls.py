from django.template.backends import django


urlsfrom django.urls import path
from rest_framework.routers import DefaultRouter
from .views import GateViewSet, FlightViewSet
from .airline_types_views import airline_types_list_create, airline_types_detail
from .flightevent_services_views import flightevent_services_list_create, flightevent_services_detail

router = DefaultRouter()
router.register(r"gates", GateViewSet, basename="gates")
router.register(r"flightevent", FlightViewSet, basename="flight")

urlpatterns = [
    # Mongo
    path("airline-types/", airline_types_list_create),
    path("airline-types/<str:id>/", airline_types_detail),
    path("flightevent-services/", flightevent_services_list_create),
    path("flightevent-services/<str:id>/", flightevent_services_detail),
]


urlpatterns += router.urls