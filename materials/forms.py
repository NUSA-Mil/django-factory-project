from django import forms
from django.contrib.auth.models import User
from .models import Role, UserProfile, Category, Manufacturer, Product, Warehouse, Stock, Review

# ==========================================
# 1. ФОРМЫ: АУТЕНТИФИКАЦИЯ И ПОЛЬЗОВАТЕЛИ
# ==========================================

class RoleForm(forms.ModelForm):
    """Форма для управления ролями пользователей"""
    class Meta:
        model = Role
        fields = '__all__'


class UserForm(forms.ModelForm):
    """Форма для основных данных системного пользователя Django"""
    # Исправлено: verbose_name заменен на label
    password = forms.CharField(widget=forms.PasswordInput(), label="Пароль")

    class Meta:
        model = User
        fields = ['username', 'password', 'email', 'first_name', 'last_name']


class UserProfileForm(forms.ModelForm):
    """Форма для кастомного профиля (аватар, телефон, био)"""
    class Meta:
        model = UserProfile
        # Исключаем связь OneToOneField(User), так как пользователь привязывается автоматически
        fields = ['avatar', 'phone', 'bio', 'role']


# ==========================================
# 2. ФОРМЫ: КАТЕГОРИИ И ПРОИЗВОДИТЕЛИ
# ==========================================

class CategoryForm(forms.ModelForm):
    """Форма для добавления и редактирования категорий товаров"""
    class Meta:
        model = Category
        fields = '__all__'


class ManufacturerForm(forms.ModelForm):
    """Форма для добавления заводов-производителей"""
    class Meta:
        model = Manufacturer
        fields = '__all__'


# ==========================================
# 3. ФОРМЫ: КАТАЛОГ ТОВАРОВ И СКЛАДСКОЙ УЧЕТ
# ==========================================

class ProductForm(forms.ModelForm):
    """Форма для строительных материалов (исправлено имя поля картинки на 'image')"""
    class Meta:
        model = Product
        fields = [
            'name',
            'category',
            'manufacturer',
            'price',
            'unit',
            'description',
            'image',  # Имя поля синхронизировано с моделью
            'is_available'
        ]


class WarehouseForm(forms.ModelForm):
    """Форма для управления точками самовывоза и складами"""
    class Meta:
        model = Warehouse
        fields = '__all__'


class StockForm(forms.ModelForm):
    """Форма для распределения остатков товаров по складам"""
    class Meta:
        model = Stock
        fields = '__all__'


# ==========================================
# 4. ФОРМЫ: ОБРАТНАЯ СВЯЗЬ И ОТЗЫВЫ
# ==========================================

class ReviewForm(forms.ModelForm):
    """Форма для публикации отзывов к стройматериалам"""
    class Meta:
        model = Review
        # Исключаем поле 'created_at', так как оно заполняется автоматически (auto_now_add=True)
        fields = ['product', 'user', 'rating', 'text']