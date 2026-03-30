import uuid
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Payment
from .forms import PaymentForm
from oders.models import Order
from products.models import Product

@login_required
def make_payment(request, order_id, product_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.user = request.user
            payment.order = order
            payment.product = product
            payment.amount = order.total_amount  # or product.price
            payment.transaction_id = str(uuid.uuid4())
            payment.save()

            # Optional: update order status
            order.is_paid = True
            order.save()

            return redirect('payment_success')
    else:
        form = PaymentForm()

    return render(request, 'payment/make_payment.html', {
        'form': form,
        'order': order,
        'product': product
    })


@login_required
def payment_success(request):
    return render(request, 'payment/payment_success.html')

