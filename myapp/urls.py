from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import AddressViewSet, EventViewSet
from .views import mobile_redirect
router = DefaultRouter()
router.register("addresses", AddressViewSet)
router.register("events", EventViewSet)

urlpatterns = [
    path("", include(router.urls)),
    path("reset-password/<uid>/<token>/", mobile_redirect, name="mobile_redirect"),
]
