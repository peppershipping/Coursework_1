from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    """Расширенный профиль пользователя с ролью"""

    ROLE_CHOICES = [
        ('admin', 'Администратор'),
        ('operator', 'Оператор'),
        ('manager', 'Менеджер'),
        ('customer', 'Клиент'),
    ]


    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile',
        verbose_name='Пользователь'
    )
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='customer',
        verbose_name='Роль'
    )
    phone = models.CharField(
        max_length=20,
        blank=True,
        verbose_name='Телефон'
    )
    address = models.TextField(
        blank=True,
        verbose_name='Адрес доставки'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата регистрации'
    )

    class Meta:
        db_table = 'user_profiles'
        verbose_name = 'Профиль пользователя'
        verbose_name_plural = 'Профили пользователей'

    def __str__(self):
        return f'{self.user.get_full_name() or self.user.username} ({self.get_role_display()})'

    def is_admin(self):
        return self.role == 'admin'

    def is_operator(self):
        return self.role == 'operator'

    def is_manager(self):
        return self.role == 'manager'

    def is_customer(self):
        return self.role == 'customer'

    def can_manage_orders(self):
        """Может управлять заказами (оператор или админ)"""
        return self.role in ('admin', 'operator')

    def can_view_reports(self):
        """Может просматривать отчёты"""
        return self.role in ('admin', 'manager')

    def can_manage_products(self):
        """Может управлять товарами"""
        return self.role in ('admin', 'operator')
