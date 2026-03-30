from django.urls import path
from . import views

urlpatterns = [
    path(
        'make/<int:order_id>/<int:product_id>/',
        views.make_payment,
        name='make_payment'
    ),
    path(
        'success/',
        views.payment_success,
        name='payment_success'
    ),
]
