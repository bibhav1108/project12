from django.urls import include
from rest_framework import routers
from .views import MovieViewSet
from django.urls import path

router= routers.DefaultRouter()
router.register(r'movies', MovieViewSet)

urlpatterns = [
    path('',include(router.urls))
    
]