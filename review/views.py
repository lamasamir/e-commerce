from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Review
from .forms import ReviewForm
from products.models import Product

@login_required
def add_review(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    # Check if user already reviewed this product (optional)
    existing_review = Review.objects.filter(user=request.user, product=product).first()
    if existing_review:
        return redirect('product_detail', pk=product.id)  # or handle update if you want

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.product = product
            review.save()
            return redirect('product_detail', pk=product.id)  # redirect to product page
    else:
        form = ReviewForm()

    return render(request, 'review/add_review.html', {'form': form, 'product': product})

