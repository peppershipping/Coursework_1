from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<int:pk>/', views.add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:pk>/', views.remove_from_cart, name='remove_from_cart'),
    path('cart/update/<int:pk>/', views.update_cart, name='update_cart'),
    path('checkout/', views.checkout_view, name='checkout'),
    path('my-orders/', views.order_list_view, name='order_list'),
    path('my-orders/<int:pk>/', views.order_detail_view, name='order_detail'),
    path('my-orders/<int:pk>/cancel/', views.cancel_order, name='cancel_order'),
    path('operator/', views.operator_panel, name='operator_panel'),
    path('operator/<int:pk>/status/', views.update_order_status, name='update_order_status'),
]
