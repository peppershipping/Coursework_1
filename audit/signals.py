"""
Сигналы Django для автоматической записи в журнал аудита.
Отслеживает создание, изменение и удаление товаров, заказов и профилей пользователей.
"""
import json
from django.db.models.signals import post_save, post_delete, pre_save
from django.dispatch import receiver
from django.forms.models import model_to_dict
from django.contrib.auth.signals import user_logged_in, user_logged_out

from audit.models import AuditLog


def _to_json(obj):
    """Преобразует объект модели в JSON-строку"""
    try:
        data = model_to_dict(obj)
        # Преобразуем Decimal и другие не-сериализуемые типы
        return json.dumps(data, ensure_ascii=False, default=str)
    except Exception:
        return '{}'


def _log(action, model_name, obj_id, obj_repr, old_data=None, new_data=None, user=None):
    """Вспомогательная функция для создания записи в журнале"""
    AuditLog.objects.create(
        user=user,
        action=action,
        model_name=model_name,
        object_id=obj_id,
        object_repr=str(obj_repr)[:300],
        old_data=old_data,
        new_data=new_data,
    )


# ─── Сигналы для модели Product ─────────────────────────────────────────────

@receiver(pre_save, sender='products.Product')
def product_pre_save(sender, instance, **kwargs):
    """Сохраняем старые данные перед изменением товара"""
    if instance.pk:
        try:
            instance._old_instance = sender.objects.get(pk=instance.pk)
        except sender.DoesNotExist:
            instance._old_instance = None
    else:
        instance._old_instance = None


@receiver(post_save, sender='products.Product')
def product_post_save(sender, instance, created, **kwargs):
    """Записываем в журнал создание или изменение товара"""
    old_inst = getattr(instance, '_old_instance', None)
    _log(
        action='CREATE' if created else 'UPDATE',
        model_name='Товар',
        obj_id=instance.pk,
        obj_repr=str(instance),
        old_data=None if old_inst is None else _to_json(old_inst),
        new_data=_to_json(instance),
    )


@receiver(post_delete, sender='products.Product')
def product_post_delete(sender, instance, **kwargs):
    """Записываем в журнал удаление товара"""
    _log(
        action='DELETE',
        model_name='Товар',
        obj_id=instance.pk,
        obj_repr=str(instance),
        old_data=_to_json(instance),
    )


# ─── Сигналы для модели Order ────────────────────────────────────────────────

@receiver(pre_save, sender='orders.Order')
def order_pre_save(sender, instance, **kwargs):
    """Сохраняем старые данные перед изменением заказа"""
    if instance.pk:
        try:
            instance._old_instance = sender.objects.get(pk=instance.pk)
        except sender.DoesNotExist:
            instance._old_instance = None
    else:
        instance._old_instance = None


@receiver(post_save, sender='orders.Order')
def order_post_save(sender, instance, created, **kwargs):
    """Записываем в журнал создание или изменение заказа"""
    old_inst = getattr(instance, '_old_instance', None)
    action = 'CREATE' if created else 'UPDATE'
    # Если изменился статус — специальная запись
    if not created and old_inst and old_inst.status != instance.status:
        action = 'ORDER_STATUS'
    _log(
        action=action,
        model_name='Заказ',
        obj_id=instance.pk,
        obj_repr=str(instance),
        old_data=None if old_inst is None else _to_json(old_inst),
        new_data=_to_json(instance),
    )


@receiver(post_delete, sender='orders.Order')
def order_post_delete(sender, instance, **kwargs):
    """Записываем в журнал удаление заказа"""
    _log(
        action='DELETE',
        model_name='Заказ',
        obj_id=instance.pk,
        obj_repr=str(instance),
        old_data=_to_json(instance),
    )


# ─── Сигналы для модели UserProfile ─────────────────────────────────────────

@receiver(post_save, sender='users.UserProfile')
def userprofile_post_save(sender, instance, created, **kwargs):
    """Записываем в журнал создание или изменение профиля"""
    _log(
        action='CREATE' if created else 'UPDATE',
        model_name='Профиль пользователя',
        obj_id=instance.pk,
        obj_repr=str(instance),
        new_data=_to_json(instance),
    )


# ─── Сигналы входа/выхода ─────────────────────────────────────────────────────

@receiver(user_logged_in)
def user_login_log(sender, request, user, **kwargs):
    """Записываем вход пользователя"""
    ip = request.META.get('REMOTE_ADDR')
    AuditLog.objects.create(
        user=user,
        action='LOGIN',
        model_name='User',
        object_id=user.pk,
        object_repr=user.username,
        ip_address=ip,
    )


@receiver(user_logged_out)
def user_logout_log(sender, request, user, **kwargs):
    """Записываем выход пользователя"""
    if user:
        ip = request.META.get('REMOTE_ADDR')
        AuditLog.objects.create(
            user=user,
            action='LOGOUT',
            model_name='User',
            object_id=user.pk,
            object_repr=user.username,
            ip_address=ip,
        )
