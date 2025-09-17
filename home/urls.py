from django.urls import path
from .views import *

urlpatterns = [
    path('products/', ProductListAPIView.as_view()),
    path('products/<int:pk>/', ProductDetailView.as_view()),
    path('orders/create/', OrderCreateView.as_view()),
    path('orders/<int:pk>/', OrderDetailView.as_view()),
    path('customers/', CustomerListAPIView.as_view(), name='customer-list'),
    path('customers/<int:pk>/', CustomerDetailAPIView.as_view(), name='customer-detail'),
    path('customers/<int:pk>/orders/', CustomerOrderListAPIView.as_view(), name='customer-orders'),
    path('orders/today/', TodayOrderListAPIView.as_view(), name='orders-today'),
    path('products/top-selling/', TopSellingProductsAPIView.as_view(), name='top-selling-products'),
    path('orders/<int:pk>/delete/', OrderDeleteAPIView.as_view(), name='order-delete'),
    path('products/low-stock/', LowStockProductsAPIView.as_view(), name='low-stock-products'),
]