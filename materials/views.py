from django.urls import reverse_lazy
from django.shortcuts import get_object_or_404, redirect
from django.views.generic import (
    TemplateView, ListView, DetailView, 
    CreateView, UpdateView, DeleteView
)
from .models import (
    Role, UserProfile, Product, Category, 
    Manufacturer, Warehouse, Review, Stock, Cart, CartItem
)
from .forms import (
    RoleForm, UserForm, UserProfileForm, CategoryForm, 
    ManufacturerForm, ProductForm, WarehouseForm, StockForm, ReviewForm
)


# ==========================================
# Вспомогательная функция для безопасного получения профиля
# ==========================================
def get_or_create_secure_profile(user):
    """
    Безопасно извлекает или создает UserProfile для пользователя.
    """
    try:
        return UserProfile.objects.get(user=user)
    except UserProfile.DoesNotExist:
        default_role = Role.objects.first()
        if not default_role:
            default_role = Role.objects.create(name="Покупатель")
        return UserProfile.objects.create(user=user, role=default_role)


# ==========================================
# 1. СТАТИЧНЫЕ СТРАНИЦЫ И КОРЗИНА
# ==========================================

class HomeView(TemplateView):
    """Главная страница завода"""
    template_name = 'front/home.html'


class AboutView(TemplateView):
    """Страница информации о компании"""
    template_name = 'front/about.html'


class CartView(TemplateView):
    """Отображение содержимого корзины текущего пользователя"""
    template_name = 'front/cart.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        if self.request.user.is_authenticated:
            profile = get_or_create_secure_profile(self.request.user)
        else:
            profile = UserProfile.objects.first()
        
        if profile:
            cart, created = Cart.objects.get_or_create(user=profile)
            context['cart'] = cart
        else:
            context['cart'] = None
            
        return context


def add_to_cart(request, product_id):
    """Добавление товара в корзину или увеличение количества"""
    product = get_object_or_404(Product, id=product_id)
    
    if request.user.is_authenticated:
        profile = get_or_create_secure_profile(request.user)
    else:
        profile = UserProfile.objects.first()
        
    if profile:
        cart, created = Cart.objects.get_or_create(user=profile)
        cart_item, item_created = CartItem.objects.get_or_create(cart=cart, product=product)
        
        if not item_created:
            cart_item.quantity += 1
            cart_item.save()
            
    return redirect('materials:cart')


def update_cart_item(request, item_id):
    """Изменение количества товара кнопками +/-"""
    if request.method == 'POST':
        item = get_object_or_404(CartItem, id=item_id)
        action = request.POST.get('action')
        
        if action == 'increase':
            item.quantity += 1
            item.save()
        elif action == 'decrease':
            if item.quantity > 1:
                item.quantity -= 1
                item.save()
            else:
                item.delete()
                
    return redirect('materials:cart')


def remove_from_cart(request, item_id):
    """Полное удаление позиции из корзины"""
    item = get_object_or_404(CartItem, id=item_id)
    item.delete()
    return redirect('materials:cart')


# ==========================================
# 2. ТОВАРЫ (папка: front/products/)
# ==========================================

class ProductListView(ListView):
    model = Product
    template_name = 'front/products/product_list.html'
    context_object_name = 'products'


class ProductDetailView(DetailView):
    model = Product
    template_name = 'front/products/product_detail.html'
    context_object_name = 'product'


class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'front/products/product_form.html'
    success_url = reverse_lazy('materials:product_list')


class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'front/products/product_form.html'
    success_url = reverse_lazy('materials:product_list')


class ProductDeleteView(DeleteView):
    model = Product
    template_name = 'front/products/product_confirm_delete.html'
    success_url = reverse_lazy('materials:product_list')


# ==========================================
# 3. КАТЕГОРИИ (папка: front/categories/)
# ==========================================

class CategoryListView(ListView):
    model = Category
    template_name = 'front/categories/category_list.html'
    context_object_name = 'categories'


class CategoryDetailView(DetailView):
    model = Category
    template_name = 'front/categories/category_detail.html'
    context_object_name = 'category'


class CategoryCreateView(CreateView):
    model = Category
    form_class = CategoryForm
    template_name = 'front/categories/category_form.html'
    success_url = reverse_lazy('materials:category_list')


class CategoryUpdateView(UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = 'front/categories/category_form.html'
    success_url = reverse_lazy('materials:category_list')


class CategoryDeleteView(DeleteView):
    model = Category
    template_name = 'front/categories/category_confirm_delete.html'
    success_url = reverse_lazy('materials:category_list')


# ==========================================
# 4. ПРОИЗВОДИТЕЛИ (папка: front/manufacturers/)
# ==========================================

class ManufacturerListView(ListView):
    model = Manufacturer
    template_name = 'front/manufacturers/manufacturer_list.html'
    context_object_name = 'manufacturers'


class ManufacturerDetailView(DetailView):
    model = Manufacturer
    template_name = 'front/manufacturers/manufacturer_detail.html'
    context_object_name = 'manufacturer'


class ManufacturerCreateView(CreateView):
    model = Manufacturer
    form_class = ManufacturerForm
    template_name = 'front/manufacturers/manufacturer_form.html'
    success_url = reverse_lazy('materials:manufacturer_list')


class ManufacturerUpdateView(UpdateView):
    model = Manufacturer
    form_class = ManufacturerForm
    template_name = 'front/manufacturers/manufacturer_form.html'
    success_url = reverse_lazy('materials:manufacturer_list')


class ManufacturerDeleteView(DeleteView):
    model = Manufacturer
    template_name = 'front/manufacturers/manufacturer_confirm_delete.html'
    success_url = reverse_lazy('materials:manufacturer_list')


# ==========================================
# 5. СКЛАДЫ (папка: front/warehouses/)
# ==========================================

class WarehouseListView(ListView):
    model = Warehouse
    template_name = 'front/warehouses/warehouse_list.html'
    context_object_name = 'warehouses'


class WarehouseDetailView(DetailView):
    model = Warehouse
    template_name = 'front/warehouses/warehouse_detail.html'
    context_object_name = 'warehouse'


class WarehouseCreateView(CreateView):
    model = Warehouse
    form_class = WarehouseForm
    template_name = 'front/warehouses/warehouse_form.html'
    success_url = reverse_lazy('materials:warehouse_list')


class WarehouseUpdateView(UpdateView):
    model = Warehouse
    form_class = WarehouseForm
    template_name = 'front/warehouses/warehouse_form.html'
    success_url = reverse_lazy('materials:warehouse_list')


class WarehouseDeleteView(DeleteView):
    model = Warehouse
    template_name = 'front/warehouses/warehouse_confirm_delete.html'
    success_url = reverse_lazy('materials:warehouse_list')


# ==========================================
# 6. ОТЗЫВЫ (папка: front/reviews/)
# ==========================================

class ReviewListView(ListView):
    model = Review
    template_name = 'front/reviews/review_list.html'
    context_object_name = 'reviews'


class ReviewDetailView(DetailView):
    model = Review
    template_name = 'front/reviews/review_detail.html'
    context_object_name = 'review'


class ReviewCreateView(CreateView):
    model = Review
    form_class = ReviewForm
    template_name = 'front/reviews/review_form.html'
    success_url = reverse_lazy('materials:review_list')


class ReviewUpdateView(UpdateView):
    model = Review
    form_class = ReviewForm
    template_name = 'front/reviews/review_form.html'
    success_url = reverse_lazy('materials:review_list')


class ReviewDeleteView(DeleteView):
    model = Review
    template_name = 'front/reviews/review_confirm_delete.html'
    success_url = reverse_lazy('materials:review_list')