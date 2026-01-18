from django.urls import path
from .views import ProductListAPIView, home

urlpatterns = [
    path('', home),
    path('api/products/', ProductListAPIView.as_view()),
]
