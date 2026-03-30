from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView,
    DetailView
)
from django.shortcuts import redirect
from .models import Category, Product, ProductImage, CategoryImage
from .forms import CategoryForm, ProductForm
from django.contrib.auth.mixins import UserPassesTestMixin
from django.db.models import Avg


class AdminRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff


# ── CATEGORY VIEWS ────────────────────────────────────────────

class CategoryListView(ListView):
    model = Category
    template_name = 'products/category_list.html'
    context_object_name = 'categories'

    def get_queryset(self):
        return Category.objects.prefetch_related('images', 'products')


class CategoryCreateView(AdminRequiredMixin, CreateView):
    model = Category
    form_class = CategoryForm
    template_name = 'products/form.html'
    success_url = reverse_lazy('category_list')

    def form_valid(self, form):
        self.object = form.save()
        for image in self.request.FILES.getlist('images'):
            CategoryImage.objects.create(category=self.object, image=image)
        return redirect(self.success_url)


class CategoryUpdateView(AdminRequiredMixin, UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = 'products/form.html'
    success_url = reverse_lazy('category_list')


class CategoryDeleteView(AdminRequiredMixin, DeleteView):
    model = Category
    template_name = 'products/category_confirm_delete.html'
    success_url = reverse_lazy('category_list')


# ── PRODUCT VIEWS ─────────────────────────────────────────────

class ProductListView(ListView):
    model = Product
    template_name = 'products/product_list.html'
    context_object_name = 'products'

    def get_queryset(self):
        queryset = super().get_queryset().annotate(avg_rating=Avg('reviews__rating'))

        category_id = self.request.GET.get('category')
        if category_id:
            queryset = queryset.filter(category_id=category_id)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # All categories for the filter pills
        context['categories'] = Category.objects.all()

        # The currently active category (if any)
        category_id = self.request.GET.get('category')
        if category_id:
            context['active_category'] = Category.objects.filter(id=category_id).first()
        else:
            context['active_category'] = None

        return context


class ProductDetailView(DetailView):
    model = Product
    template_name = 'products/product_detail.html'
    context_object_name = 'product'


class ProductCreateView(AdminRequiredMixin, CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'products/product_form.html'

    def form_valid(self, form):
        self.object = form.save()
        for image in self.request.FILES.getlist('images'):
            ProductImage.objects.create(product=self.object, image=image)
        return redirect('product_list')


class ProductUpdateView(AdminRequiredMixin, UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'products/product_form.html'
    success_url = reverse_lazy('product_list')


class ProductDeleteView(AdminRequiredMixin, DeleteView):
    model = Product
    template_name = 'products/product_confirm_delete.html'
    success_url = reverse_lazy('product_list')


