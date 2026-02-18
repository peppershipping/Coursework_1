from django.db import models
from django.contrib.auth.models import User


class AuditLog(models.Model):
    """Журнал действий пользователей"""

    ACTION_CHOICES = [
        ('CREATE', 'Создание'),
        ('UPDATE', 'Изменение'),
        ('DELETE', 'Удаление'),
        ('LOGIN', 'Вход'),
        ('LOGOUT', 'Выход'),
        ('ORDER_STATUS', 'Смена статуса заказа'),
        ('VIEW', 'Просмотр'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='audit_logs',
        verbose_name='Пользователь'
    )
    action = models.CharField(
        max_length=20,
        choices=ACTION_CHOICES,
        verbose_name='Действие'
    )
    model_name = models.CharField(
        max_length=100,
        blank=True,
        verbose_name='Модель (таблица)'
    )
    object_id = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name='ID объекта'
    )
    object_repr = models.CharField(
        max_length=300,
        blank=True,
        verbose_name='Представление объекта'
    )
    old_data = models.TextField(
        blank=True,
        null=True,
        verbose_name='Старые данные (JSON)'
    )
    new_data = models.TextField(
        blank=True,
        null=True,
        verbose_name='Новые данные (JSON)'
    )
    ip_address = models.GenericIPAddressField(
        null=True,
        blank=True,
        verbose_name='IP-адрес'
    )
    timestamp = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата и время'
    )

    class Meta:
        db_table = 'audit_log'
        verbose_name = 'Запись журнала'
        verbose_name_plural = 'Журнал действий'
        ordering = ['-timestamp']

    def __str__(self):
        user_str = self.user.username if self.user else 'Аноним'
        return f'[{self.timestamp.strftime("%d.%m.%Y %H:%M")}] {user_str} — {self.get_action_display()} {self.model_name}'
