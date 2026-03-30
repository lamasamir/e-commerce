from django.db import transaction
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Order, OrderItem
from products.models import Product


@login_required
def create_order(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method != "POST":
        return redirect('product_detail', product.id)

    # ── Get form data ──────────────────────────────
    try:
        quantity = int(request.POST.get('quantity', 1))
    except (TypeError, ValueError):
        return render(request, 'oders/error.html', {
            'message': 'Invalid quantity.'
        })

    payment_method = request.POST.get('payment_method', '')

    # ── Validation ────────────────────────────────
    if quantity <= 0:
        return render(request, 'oders/error.html', {
            'message': 'Invalid quantity.'
        })

    if quantity > product.stock:
        return render(request, 'oders/error.html', {
            'message': 'Not enough stock available.'
        })

    if not payment_method:
        return render(request, 'oders/error.html', {
            'message': 'Please select a payment method.'
        })

    # ── Create order and order item atomically ────
    with transaction.atomic():
        order = Order.objects.create(
            user=request.user,
            payment_method=payment_method,
            customer_name=request.user.get_full_name() or request.user.username,
            customer_email=request.user.email,
        )

        OrderItem.objects.create(
            order=order,
            product=product,
            quantity=quantity,
            price=product.price,
        )

        # Deduct stock
        product.stock -= quantity
        product.save()

        # Set order status for cash on delivery
        if payment_method == 'cash':
            order.is_paid = False
            order.status = 'confirmed'
            order.save()
            return redirect('order_detail', order.id)

    # For other payment methods, go to payment page
    return redirect('make_payment', order_id=order.id, product_id=product.id)




@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    items = order.items.all()
    total = sum(item.get_total_price() for item in items)

    return render(request, 'oders/order_detail.html', {
        'order': order,
        'items': items,
        'total': total,
    })


@login_required
def order_list(request):
    orders = Order.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(request, 'oders/order_list.html', {'orders': orders})