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
    Если профиль создается заново, автоматически привязывает первую попавшуюся 
    роль из БД во избежание ошибки IntegrityError (NOT NULL для role_id).
    """
    try:
        # Пробуем найти существующий профиль
        return UserProfile.objects.get(user=user)
    except UserProfile.DoesNotExist:
        # Если профиля нет, берем дефолтную роль из базы
        default_role = Role.objects.first()
        if not default_role:
            # Если ролей в базе вообще 0, создаем временную заглушку, чтобы база не упала
            default_role = Role.objects.create(name="Покупатель")
        
        # Создаем профиль с гарантированной ролью
        return UserProfile.objects.create(user=user, role=default_role)


# ==========================================
# 1. СТАТИЧНЫЕ СТРАНИЦЫ И КОРЗИНА
# ==========================================

class HomeView(TemplateView):
    """Главная страница завода"""
    template_name = 'materials/home.html'


class AboutView(TemplateView):
    """Страница информации о компании"""
    template_name = 'materials/about.html'


class CartView(TemplateView):
    """Отображение содержимого корзины текущего пользователя"""
    template_name = 'materials/cart.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Логика определения профиля пользователя через безопасную функцию
        if self.request.user.is_authenticated:
            profile = get_or_create_secure_profile(self.request.user)
        else:
            profile = UserProfile.objects.first()
        
        # Получаем или создаем корзину для этого профиля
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
# 2. ДЖЕНЕРИКИ ДЛЯ ОТОБРАЖЕНИЯ И CRUD ДАННЫХ
# ==========================================

# --- ТАБЛИЦА 1: ТОВАРЫ (Папка: products) ---

class ProductListView(ListView):
    """Вывод всех товаров в виде карточек"""
    model = Product
    template_name = 'materials/products/product_list.html'
    context_object_name = 'products'


class ProductDetailView(DetailView):
    """Вывод подробной информации о конкретном стройматериале"""
    model = Product
    template_name = 'materials/products/product_detail.html'
    context_object_name = 'product'


class ProductCreateView(CreateView):
    """Добавление нового товара"""
    model = Product
    form_class = ProductForm
    template_name = 'materials/products/product_form.html'
    success_url = reverse_lazy('materials:product_list')


class ProductUpdateView(UpdateView):
    """Редактирование существующего товара"""
    model = Product
    form_class = ProductForm
    template_name = 'materials/products/product_form.html'
    success_url = reverse_lazy('materials:product_list')


class ProductDeleteView(DeleteView):
    """Удаление товара из базы данных"""
    model = Product
    template_name = 'materials/products/product_confirm_delete.html'
    success_url = reverse_lazy('materials:product_list')


# --- ТАБЛИЦА 2: КАТЕГОРИИ (Папка: categories) ---

class CategoryListView(ListView):
    """Список категорий материалов"""
    model = Category
    template_name = 'materials/categories/category_list.html'
    context_object_name = 'categories'


class CategoryDetailView(DetailView):
    """Товары внутри конкретной категории"""
    model = Category
    template_name = 'materials/categories/category_detail.html'
    context_object_name = 'category'


class CategoryCreateView(CreateView):
    """Создание новой категории"""
    model = Category
    form_class = CategoryForm
    template_name = 'materials/categories/category_form.html'
    success_url = reverse_lazy('materials:category_list')


class CategoryUpdateView(UpdateView):
    """Редактирование категории"""
    model = Category
    form_class = CategoryForm
    template_name = 'materials/categories/category_form.html'
    success_url = reverse_lazy('materials:category_list')


class CategoryDeleteView(DeleteView):
    """Удаление категории"""
    model = Category
    template_name = 'materials/categories/category_confirm_delete.html'
    success_url = reverse_lazy('materials:category_list')


# --- ТАБЛИЦА 3: ПРОИЗВОДИТЕЛИ (Папка: manufacturers) ---

class ManufacturerListView(ListView):
    """Список заводов-партнеров"""
    model = Manufacturer
    template_name = 'materials/manufacturers/manufacturer_list.html'
    context_object_name = 'manufacturers'


class ManufacturerDetailView(DetailView):
    """Детальная информация о заводе и его истории"""
    model = Manufacturer
    template_name = 'materials/manufacturers/manufacturer_detail.html'
    context_object_name = 'manufacturer'


class ManufacturerCreateView(CreateView):
    """Добавление нового производителя"""
    model = Manufacturer
    form_class = ManufacturerForm
    template_name = 'materials/manufacturers/manufacturer_form.html'
    success_url = reverse_lazy('materials:manufacturer_list')


class ManufacturerUpdateView(UpdateView):
    """Редактирование данных завода"""
    model = Manufacturer
    form_class = ManufacturerForm
    template_name = 'materials/manufacturers/manufacturer_form.html'
    success_url = reverse_lazy('materials:manufacturer_list')


class ManufacturerDeleteView(DeleteView):
    """Удаление производителя из системы"""
    model = Manufacturer
    template_name = 'materials/manufacturers/manufacturer_confirm_delete.html'
    success_url = reverse_lazy('materials:manufacturer_list')


# --- ТАБЛИЦА 4: СКЛАДЫ (Папка: warehouses) ---

class WarehouseListView(ListView):
    """Список доступных точек самовывоза и складов"""
    model = Warehouse
    template_name = 'materials/warehouses/warehouse_list.html'
    context_object_name = 'warehouses'


class WarehouseDetailView(DetailView):
    """Информация о конкретном складе (адрес, телефон)"""
    model = Warehouse
    template_name = 'materials/warehouses/warehouse_detail.html'
    context_object_name = 'warehouse'


class WarehouseCreateView(CreateView):
    """Регистрация нового склада"""
    model = Warehouse
    form_class = WarehouseForm
    template_name = 'materials/warehouses/warehouse_form.html'
    success_url = reverse_lazy('materials:warehouse_list')


class WarehouseUpdateView(UpdateView):
    """Изменение реквизитов склада"""
    model = Warehouse
    form_class = WarehouseForm
    template_name = 'materials/warehouses/warehouse_form.html'
    success_url = reverse_lazy('materials:warehouse_list')


class WarehouseDeleteView(DeleteView):
    """Удаление складской точки"""
    model = Warehouse
    template_name = 'materials/warehouses/warehouse_confirm_delete.html'
    success_url = reverse_lazy('materials:warehouse_list')


# --- ТАБЛИЦА 5: ОТЗЫВЫ (Папка: reviews) ---

class ReviewListView(ListView):
    """Список всех отзывов от клиентов завода"""
    model = Review
    template_name = 'materials/reviews/review_list.html'
    context_object_name = 'reviews'


class ReviewDetailView(DetailView):
    """Просмотр отдельного развернутого отзыва"""
    model = Review
    template_name = 'materials/reviews/review_detail.html'
    context_object_name = 'review'


class ReviewCreateView(CreateView):
    """Оставить отзыв к товару"""
    model = Review
    form_class = ReviewForm
    template_name = 'materials/reviews/review_form.html'
    success_url = reverse_lazy('materials:review_list')


class ReviewUpdateView(UpdateView):
    """Модерация или изменение текста отзыва"""
    model = Review
    form_class = ReviewForm
    template_name = 'materials/reviews/review_form.html'
    success_url = reverse_lazy('materials:review_list')


class ReviewDeleteView(DeleteView):
    """Удаление отзыва"""
    model = Review
    template_name = 'materials/reviews/review_confirm_delete.html'
    success_url = reverse_lazy('materials:review_list')