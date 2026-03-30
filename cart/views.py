from django.shortcuts import render, get_object_or_404, redirect
from .models import Cart, CartItem
from .forms import CartItemForm

def cart_detail(request, cart_id):
    """Display all items in the cart."""
    cart = get_object_or_404(Cart, id=cart_id)
    items = cart.items.all()
    total_price = sum(item.get_total_price() for item in items)
    return render(request, 'cart/cart_detail.html', {
        'cart': cart,
        'items': items,
        'total_price': total_price
    })


def add_cart_item(request, cart_id):
    """Add an item to the cart."""
    cart = get_object_or_404(Cart, id=cart_id)
    if request.method == 'POST':
        form = CartItemForm(request.POST)
        if form.is_valid():
            cart_item = form.save(commit=False)
            cart_item.cart = cart
            cart_item.save()
            return redirect('cart_detail', cart_id=cart.id)
    else:
        form = CartItemForm()
    return render(request, 'cart/add_cart_item.html', {'form': form, 'cart': cart})


def edit_cart_item(request, item_id):
    """Edit an existing cart item."""
    item = get_object_or_404(CartItem, id=item_id)
    if request.method == 'POST':
        form = CartItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('cart_detail', cart_id=item.cart.id)
    else:
        form = CartItemForm(instance=item)
    return render(request, 'cart/edit_cart_item.html', {'form': form, 'item': item})


def delete_cart_item(request, item_id):
    """Delete a cart item."""
    item = get_object_or_404(CartItem, id=item_id)
    cart_id = item.cart.id
    item.delete()
    return redirect('cart_detail', cart_id=cart_id)

