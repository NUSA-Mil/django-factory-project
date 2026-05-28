from django.db import models
from django.contrib.auth.models import User, Group

# ==========================================
# 1. ТАБЛИЦА: Роли пользователей (Связана со стандартной Group)
# ==========================================
class Role(models.Model):
    name = models.CharField(max_length=50, verbose_name="Название роли")
    django_group = models.OneToOneField(
        Group, 
        on_delete=models.CASCADE, 
        related_name='custom_role', 
        verbose_name="Соответствующая группа Django",
        null=True,
        blank=True
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Роль"
        verbose_name_plural = "Роли"


# ==========================================
# 2. ТАБЛИЦА: Пользователи (Расширенный профиль, связанный с User)
# ==========================================
class UserProfile(models.Model):
    user = models.OneToOneField(
        User, 
        on_delete=models.CASCADE, 
        related_name='profile', 
        verbose_name="Пользователь (Django)"
    )
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name="Аватар профиля")
    phone = models.CharField(max_length=20, blank=True, verbose_name="Номер телефона")
    bio = models.TextField(blank=True, verbose_name="О себе / Дополнительная инфа")
    role = models.ForeignKey(Role, on_delete=models.PROTECT, verbose_name="Роль")

    def __str__(self):
        return self.user.username

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"


# ==========================================
# 3. ТАБЛИЦА: Категории товаров (ТАБЛИЦА С ФОТО №1)
# ==========================================
class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название категории")
    description = models.TextField(blank=True, verbose_name="Описание")
    image = models.ImageField(upload_to='categories/', verbose_name="Изображение категории")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"


# ==========================================
# 4. ТАБЛИЦА: Производители
# ==========================================
class Manufacturer(models.Model):
    name = models.CharField(max_length=150, verbose_name="Название компании")
    country = models.CharField(max_length=100, verbose_name="Страна")
    description = models.TextField(blank=True, verbose_name="О производителе")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Производитель"
        verbose_name_plural = "Производители"


# ==========================================
# 5. ТАБЛИЦА: Товары / Стройматериалы (ТАБЛИЦА С ФОТО №2)
# ==========================================
class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name="Наименование товара")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', verbose_name="Категория")
    manufacturer = models.ForeignKey(Manufacturer, on_delete=models.CASCADE, verbose_name="Производитель")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена за ед.")
    unit = models.CharField(max_length=20, default="шт.", verbose_name="Единица измерения")
    description = models.TextField(verbose_name="Подробное описание")
    image = models.ImageField(upload_to='products/', verbose_name="Изображение товара")
    is_available = models.BooleanField(default=True, verbose_name="В наличии")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"


# ==========================================
# 6. ТАБЛИЦА: Склады
# ==========================================
class Warehouse(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название склада")
    address = models.CharField(max_length=255, verbose_name="Адрес склада")
    phone = models.CharField(max_length=20, verbose_name="Телефон склада")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Склад"
        verbose_name_plural = "Склады"


# ==========================================
# 7. ТАБЛИЦА: Наличие на складах (Связующая)
# ==========================================
class Stock(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name="Товар")
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, verbose_name="Склад")
    quantity = models.PositiveIntegerField(verbose_name="Количество на складе")

    def __str__(self):
        return f"{self.product.name} на {self.warehouse.name} ({self.quantity} {self.product.unit})"

    class Meta:
        verbose_name = "Запас на складе"
        verbose_name_plural = "Запасы на складах"


# ==========================================
# 8. ТАБЛИЦА: Отзывы к товарам
# ==========================================
class Review(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews', verbose_name="Товар")
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, verbose_name="Пользователь")
    rating = models.PositiveIntegerField(verbose_name="Оценка (1-5)")
    text = models.TextField(verbose_name="Текст отзыва")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата публикации")

    def __str__(self):
        return f"Отзыв от {self.user.user.username} на {self.product.name}"

    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"
        
        
# ==========================================
# 9. ТАБЛИЦА: Корзина покупателя
# ==========================================
class Cart(models.Model):
    user = models.OneToOneField(
        UserProfile, 
        on_delete=models.CASCADE, 
        related_name='cart', 
        verbose_name="Владелец корзины"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    def __str__(self):
        return f"Корзина: {self.user.user.username}"

    @property
    def total_price(self):
        """Считает общую стоимость всех товаров в корзине"""
        return sum(item.item_total_price for item in self.items.all())

    class Meta:
        verbose_name = "Корзина"
        verbose_name_plural = "Корзины"


# ==========================================
# 10. ТАБЛИЦА: Элементы корзины (Связующая)
# ==========================================
class CartItem(models.Model):
    cart = models.ForeignKey(
        Cart, 
        on_delete=models.CASCADE, 
        related_name='items', 
        verbose_name="Корзина"
    )
    product = models.ForeignKey(
        Product, 
        on_delete=models.CASCADE, 
        verbose_name="Товар"
    )
    quantity = models.PositiveIntegerField(
        default=1, 
        verbose_name="Количество"
    )

    def __str__(self):
        return f"{self.product.name} ({self.quantity} {self.product.unit})"

    @property
    def item_total_price(self):
        """Считает стоимость позиции: Цена товара * Количество"""
        return self.product.price * self.quantity

    class Meta:
        verbose_name = "Товар в корзине"
        verbose_name_plural = "Товары в корзине"