from django.urls import include
from rest_framework import routers
from .views import ProductViewSet
from django.urls import path

router= routers.DefaultRouter()
router.register(r'products', ProductViewSet)

urlpatterns = [
    path('',include(router.urls))
    
]