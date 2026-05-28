from django.contrib import admin
from django.utils.html import format_html
from .models import (
    Role, UserProfile, Category, Manufacturer, 
    Product, Warehouse, Stock, Review, Cart, CartItem
)

# ==========================================
# 0. ИНЛАЙНЫ (СВЯЗАННЫЕ ТАБЛИЦЫ ДЛЯ ОТОБРАЖЕНИЯ ВНУТРИ ОСНОВНЫХ)
# ==========================================

class StockInline(admin.TabularInline):
    """Отображение остатков товаров прямо внутри карточки склада или товара"""
    model = Stock
    extra = 1
    autocomplete_fields = ['product', 'warehouse']


class CartItemInline(admin.TabularInline):
    """Отображение позиций материалов прямо внутри карточки корзины"""
    model = CartItem
    extra = 0
    readonly_fields = ['get_item_total_price']
    autocomplete_fields = ['product']

    @admin.display(description="Итоговая стоимость позиции")
    def get_item_total_price(self, obj):
        # Используем свойство @property из вашей модели CartItem
        return f"{obj.item_total_price} руб."


# ==========================================
# 1. АДМИНИСТРИРОВАНИЕ ПОЛЬЗОВАТЕЛЕЙ И РОЛЕЙ
# ==========================================

@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'django_group')
    search_fields = ('name',)
    list_display_links = ('id', 'name')


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('get_username', 'get_full_name', 'get_email', 'phone', 'role', 'show_avatar')
    list_filter = ('role',)
    search_fields = ('user__username', 'user__first_name', 'user__last_name', 'user__email', 'phone')
    list_editable = ('role',)
    list_display_links = ('get_username',)

    @admin.display(description="Имя пользователя (Логин)")
    def get_username(self, obj):
        return obj.user.username

    @admin.display(description="ФИО")
    def get_full_name(self, obj):
        return f"{obj.user.last_name} {obj.user.first_name}".strip() or "Не указано"

    @admin.display(description="Электронная почта")
    def get_email(self, obj):
        return obj.user.email

    @admin.display(description="Аватар")
    def show_avatar(self, obj):
        if obj.avatar:
            return format_html('<img src="{}" style="width: 35px; height: 35px; border-radius: 50%; object-fit: cover;" />', obj.avatar.url)
        return "Нет фото"


# ==========================================
# 2. АДМИНИСТРИРОВАНИЕ КАТАЛОГА И ПРОДУКЦИИ
# ==========================================

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'show_image', 'name', 'description_short')
    search_fields = ('name', 'description')
    list_display_links = ('id', 'name')

    @admin.display(description="Описание")
    def description_short(self, obj):
        if obj.description and len(obj.description) > 60:
            return f"{obj.description[:60]}..."
        return obj.description

    @admin.display(description="Миниатюра")
    def show_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width: 50px; height: 40px; border-radius: 4px; object-fit: cover;" />', obj.image.url)
        return "—"


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'show_image', 'name', 'category', 'manufacturer', 'price', 'unit', 'is_available')
    list_filter = ('category', 'manufacturer', 'is_available')
    search_fields = ('name', 'description')
    list_editable = ('price', 'is_available')
    list_display_links = ('id', 'name')
    inlines = [StockInline]

    @admin.display(description="Изображение")
    def show_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width: 50px; height: 40px; border-radius: 4px; object-fit: cover;" />', obj.image.url)
        return "❌ Нет фото"


@admin.register(Manufacturer)
class ManufacturerAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'country')
    search_fields = ('name', 'country')
    list_filter = ('country',)
    list_display_links = ('id', 'name')


# ==========================================
# 3. СКЛАДСКОЙ УЧЕТ И КОРЗИНЫ ПОКУПАТЕЛЕЙ
# ==========================================

@admin.register(Warehouse)
class WarehouseAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'address', 'phone')
    search_fields = ('name', 'address')
    list_display_links = ('id', 'name')
    inlines = [StockInline]


@admin.register(Stock)
class StockAdmin(admin.ModelAdmin):
    # Исправлено: добавляем реальное поле quantity в list_display, чтобы его можно было редактировать в list_editable
    list_display = ('product', 'warehouse', 'quantity', 'get_unit')
    list_filter = ('warehouse', 'product__category')
    search_fields = ('product__name', 'warehouse__name')
    list_editable = ('quantity',)
    autocomplete_fields = ['product', 'warehouse']

    @admin.display(description="Ед. изм.")
    def get_unit(self, obj):
        return obj.product.unit


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('id', 'get_client', 'total_items_count', 'get_total_price')
    search_fields = ('user__user__username', 'user__phone')
    list_display_links = ('id', 'get_client')
    inlines = [CartItemInline]

    @admin.display(description="Покупатель")
    def get_client(self, obj):
        return f"{obj.user.user.username} ({obj.user.role.name})"

    @admin.display(description="Кол-во позиций")
    def total_items_count(self, obj):
        return obj.items.count()

    @admin.display(description="Общая стоимость")
    def get_total_price(self, obj):
        # Используем свойство @property из вашей модели Cart
        return f"{obj.total_price} руб."


# ==========================================
# 4. ОБРАТНАЯ СВЯЗЬ И МОДЕРАЦИЯ
# ==========================================

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'product', 'get_username', 'stars', 'created_at')
    list_filter = ('rating', 'created_at', 'product__category')
    search_fields = ('product__name', 'user__user__username', 'text')
    readonly_fields = ('created_at',)
    list_display_links = ('id', 'product')

    @admin.display(description="Автор отзыва")
    def get_username(self, obj):
        return obj.user.user.username

    @admin.display(description="Оценка")
    def stars(self, obj):
        return "★" * obj.rating + "☆" * (5 - obj.rating)