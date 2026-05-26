from django.views.generic import TemplateView, ListView, DetailView
from .models import Product, Category, Manufacturer, Warehouse, Review

# ==========================================
# 1. СТАТИЧНЫЕ СТРАНИЦЫ (В корне папки materials)
# ==========================================

class HomeView(TemplateView):
    """Главная страница завода"""
    template_name = 'materials/home.html'


class AboutView(TemplateView):
    """Страница информации о компании"""
    template_name = 'materials/about.html'


class CartView(TemplateView):
    """Страница корзины (пока только верстка)"""
    template_name = 'materials/cart.html'


# ==========================================
# 2. ДЖЕНЕРИКИ ДЛЯ ОТОБРАЖЕНИЯ ДАННЫХ (Разложены по подпапкам)
# ==========================================

# --- ТАБЛИЦА 1: ТОВАРЫ (Папка: products) ---
class ProductListView(ListView):
    """Вывод всех товаров в виде карточек"""
    model = Product
    template_name = 'materials/products/product_list.html'  # Путь изменен
    context_object_name = 'products'

class ProductDetailView(DetailView):
    """Вывод подробной информации о конкретном стройматериале"""
    model = Product
    template_name = 'materials/products/product_detail.html'  # Путь изменен
    context_object_name = 'product'


# --- ТАБЛИЦА 2: КАТЕГОРИИ (Папка: categories) ---
class CategoryListView(ListView):
    """Список категорий материалов"""
    model = Category
    template_name = 'materials/categories/category_list.html'  # Путь изменен
    context_object_name = 'categories'

class CategoryDetailView(DetailView):
    """Товары внутри конкретной категории"""
    model = Category
    template_name = 'materials/categories/category_detail.html'  # Путь изменен
    context_object_name = 'category'


# --- ТАБЛИЦА 3: ПРОИЗВОДИТЕЛИ (Папка: manufacturers) ---
class ManufacturerListView(ListView):
    """Список заводов-партнеров"""
    model = Manufacturer
    template_name = 'materials/manufacturers/manufacturer_list.html'  # Путь изменен
    context_object_name = 'manufacturers'

class ManufacturerDetailView(DetailView):
    """Детальная информация о заводе и его истории"""
    model = Manufacturer
    template_name = 'materials/manufacturers/manufacturer_detail.html'  # Путь изменен
    context_object_name = 'manufacturer'


# --- ТАБЛИЦА 4: СКЛАДЫ (Папка: warehouses) ---
class WarehouseListView(ListView):
    """Список доступных точек самовывоза и складов"""
    model = Warehouse
    template_name = 'materials/warehouses/warehouse_list.html'  # Путь изменен
    context_object_name = 'warehouses'

class WarehouseDetailView(DetailView):
    """Информация о конкретном складе (адрес, телефон)"""
    model = Warehouse
    template_name = 'materials/warehouses/warehouse_detail.html'  # Путь изменен
    context_object_name = 'warehouse'


# --- ТАБЛИЦА 5: ОТЗЫВЫ (Папка: reviews) ---
class ReviewListView(ListView):
    """Список всех отзывов от клиентов завода"""
    model = Review
    template_name = 'materials/reviews/review_list.html'  # Путь изменен
    context_object_name = 'reviews'

class ReviewDetailView(DetailView):
    """Просмотр отдельного развернутого отзыва"""
    model = Review
    template_name = 'materials/reviews/review_detail.html'  # Путь изменен
    context_object_name = 'review'