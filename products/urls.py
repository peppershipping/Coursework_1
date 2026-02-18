from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    path('', views.home_view, name='home'),
    path('catalog/', views.catalog_view, name='catalog'),
    path('product/<int:pk>/', views.product_detail_view, name='detail'),
    path('create/', views.product_create_view, name='create'),
    path('product/<int:pk>/edit/', views.product_edit_view, name='edit'),
    path('product/<int:pk>/delete/', views.product_delete_view, name='delete'),
]
