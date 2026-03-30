from django.urls import path
from . import views

urlpatterns = [
    path('cart/<int:cart_id>/', views.cart_detail, name='cart_detail'),
    path('cart/<int:cart_id>/add/', views.add_cart_item, name='add_cart_item'),
    path('cart/item/<int:item_id>/edit/', views.edit_cart_item, name='edit_cart_item'),
    path('cart/item/<int:item_id>/delete/', views.delete_cart_item, name='delete_cart_item'),
]
