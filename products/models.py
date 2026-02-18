from django.db import models
from django.utils.text import slugify


class Category(models.Model):
    """Категория игрушек"""

    name = models.CharField(
        max_length=100,
        verbose_name='Название категории'
    )
    slug = models.SlugField(
        max_length=100,
        unique=True,
        verbose_name='URL-slug'
    )
    description = models.TextField(
        blank=True,
        verbose_name='Описание'
    )
    image = models.ImageField(
        upload_to='categories/',
        blank=True,
        null=True,
        verbose_name='Изображение'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='Активна'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )

    class Meta:
        db_table = 'categories'
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name, allow_unicode=True)
        super().save(*args, **kwargs)


class Product(models.Model):
    """Товар (игрушка) в магазине"""

    STATUS_CHOICES = [
        ('active', 'Активен'),
        ('inactive', 'Неактивен'),
        ('out_of_stock', 'Нет в наличии'),
    ]

    name = models.CharField(
        max_length=200,
        verbose_name='Название товара'
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        related_name='products',
        verbose_name='Категория'
    )
    description = models.TextField(
        blank=True,
        verbose_name='Описание'
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Цена (руб.)'
    )
    stock = models.PositiveIntegerField(
        default=0,
        verbose_name='Количество на складе'
    )
    image = models.ImageField(
        upload_to='products/',
        blank=True,
        null=True,
        verbose_name='Изображение'
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='active',
        verbose_name='Статус'
    )
    age_from = models.PositiveSmallIntegerField(
        default=0,
        verbose_name='Возраст от (лет)'
    )
    age_to = models.PositiveSmallIntegerField(
        default=99,
        verbose_name='Возраст до (лет)'
    )
    brand = models.CharField(
        max_length=100,
        blank=True,
        verbose_name='Бренд'
    )
    is_bestseller = models.BooleanField(
        default=False,
        verbose_name='Бестселлер'
    )
    discount_percent = models.PositiveSmallIntegerField(
        default=0,
        verbose_name='Скидка (%)'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата добавления'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Дата обновления'
    )

    class Meta:
        db_table = 'products'
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    def is_available(self):
        return self.status == 'active' and self.stock > 0

    def get_discounted_price(self):
        """Цена с учётом скидки"""
        if self.discount_percent and self.discount_percent > 0:
            from decimal import Decimal
            discount = self.price * Decimal(self.discount_percent) / Decimal(100)
            return (self.price - discount).quantize(Decimal('0.01'))
        return self.price

    def get_status_badge(self):
        badges = {
            'active': 'success',
            'inactive': 'secondary',
            'out_of_stock': 'danger',
        }
        return badges.get(self.status, 'secondary')
