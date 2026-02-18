from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from products.models import Product
from .models import Cart, CartItem, Order, OrderItem
from audit.models import AuditLog


def _get_or_create_cart(user):
    cart, _ = Cart.objects.get_or_create(user=user)
    return cart


@login_required
def cart_view(request):
    """Просмотр корзины"""
    cart = _get_or_create_cart(request.user)
    items = cart.items.select_related('product').all()
    return render(request, 'orders/cart.html', {
        'cart': cart,
        'items': items,
    })


@login_required
def add_to_cart(request, pk):
    """Добавить товар в корзину"""
    product = get_object_or_404(Product, pk=pk, status='active')

    if product.stock <= 0:
        messages.error(request, 'Товар закончился на складе.')
        return redirect('products:detail', pk=pk)

    cart = _get_or_create_cart(request.user)
    item, created = CartItem.objects.get_or_create(cart=cart, product=product)

    if not created:
        if item.quantity < product.stock:
            item.quantity += 1
            item.save()
            messages.success(request, f'Количество товара «{product.name}» увеличено.')
        else:
            messages.warning(request, f'Нельзя добавить больше — на складе только {product.stock} шт.')
    else:
        messages.success(request, f'Товар «{product.name}» добавлен в корзину.')

    return redirect('orders:cart')


@login_required
def remove_from_cart(request, pk):
    """Удалить товар из корзины"""
    cart = _get_or_create_cart(request.user)
    item = get_object_or_404(CartItem, pk=pk, cart=cart)
    product_name = item.product.name
    item.delete()
    messages.info(request, f'Товар «{product_name}» удалён из корзины.')
    return redirect('orders:cart')


@login_required
def update_cart(request, pk):
    """Изменить количество товара в корзине"""
    cart = _get_or_create_cart(request.user)
    item = get_object_or_404(CartItem, pk=pk, cart=cart)
    quantity = int(request.POST.get('quantity', 1))

    if quantity <= 0:
        item.delete()
        messages.info(request, 'Товар удалён из корзины.')
    elif quantity > item.product.stock:
        messages.warning(request, f'На складе только {item.product.stock} шт.')
        item.quantity = item.product.stock
        item.save()
    else:
        item.quantity = quantity
        item.save()

    return redirect('orders:cart')


@login_required
def checkout_view(request):
    """Оформление заказа"""
    cart = _get_or_create_cart(request.user)
    items = cart.items.select_related('product').all()

    if not items:
        messages.warning(request, 'Ваша корзина пуста.')
        return redirect('orders:cart')

    # Получаем адрес из профиля пользователя
    try:
        default_address = request.user.profile.address
    except Exception:
        default_address = ''

    if request.method == 'POST':
        delivery_address = request.POST.get('delivery_address', '').strip()
        payment_method = request.POST.get('payment_method', 'card')
        comment = request.POST.get('comment', '').strip()

        if not delivery_address:
            messages.error(request, 'Укажите адрес доставки.')
        else:
            with transaction.atomic():
                # Создаём заказ
                order = Order.objects.create(
                    user=request.user,
                    delivery_address=delivery_address,
                    payment_method=payment_method,
                    comment=comment,
                    status='new',
                )

                # Переносим позиции из корзины в заказ
                for cart_item in items:
                    OrderItem.objects.create(
                        order=order,
                        product=cart_item.product,
                        product_name=cart_item.product.name,
                        quantity=cart_item.quantity,
                        price=cart_item.product.price,
                    )
                    # Уменьшаем остаток на складе
                    cart_item.product.stock -= cart_item.quantity
                    if cart_item.product.stock <= 0:
                        cart_item.product.stock = 0
                        cart_item.product.status = 'out_of_stock'
                    cart_item.product.save()

                # Подсчитываем итоговую сумму
                order.calculate_total()

                # Очищаем корзину
                cart.items.all().delete()

            messages.success(request, f'Заказ №{order.pk} успешно оформлен!')
            return redirect('orders:order_detail', pk=order.pk)

    return render(request, 'orders/checkout.html', {
        'cart': cart,
        'items': items,
        'default_address': default_address,
    })


@login_required
def order_list_view(request):
    """Список заказов пользователя"""
    orders = Order.objects.filter(user=request.user).prefetch_related('items')
    return render(request, 'orders/order_list.html', {'orders': orders})


@login_required
def order_detail_view(request, pk):
    """Детали заказа"""
    # Клиент видит только свои заказы; оператор/администратор — любые
    try:
        profile = request.user.profile
        if profile.can_manage_orders():
            order = get_object_or_404(Order, pk=pk)
        else:
            order = get_object_or_404(Order, pk=pk, user=request.user)
    except Exception:
        order = get_object_or_404(Order, pk=pk, user=request.user)

    items = order.items.select_related('product')
    return render(request, 'orders/order_detail.html', {
        'order': order,
        'items': items,
    })


@login_required
def cancel_order(request, pk):
    """Отмена заказа клиентом"""
    order = get_object_or_404(Order, pk=pk, user=request.user)

    if not order.can_be_cancelled():
        messages.error(request, 'Этот заказ уже нельзя отменить.')
        return redirect('orders:order_detail', pk=pk)

    if request.method == 'POST':
        # Возвращаем товары на склад
        for item in order.items.select_related('product'):
            if item.product:
                item.product.stock += item.quantity
                if item.product.status == 'out_of_stock':
                    item.product.status = 'active'
                item.product.save()

        order.status = 'cancelled'
        order.save()
        messages.info(request, f'Заказ №{order.pk} отменён.')
        return redirect('orders:order_list')

    return render(request, 'orders/order_cancel_confirm.html', {'order': order})


# ─── Панель оператора ─────────────────────────────────────────────────────────

@login_required
def operator_panel(request):
    """Панель управления заказами для оператора"""
    try:
        profile = request.user.profile
        if not profile.can_manage_orders():
            messages.error(request, 'Доступ запрещён.')
            return render(request, '403.html', status=403)
    except Exception:
        return render(request, '403.html', status=403)

    status_filter = request.GET.get('status', '')
    orders = Order.objects.select_related('user').prefetch_related('items')
    if status_filter:
        orders = orders.filter(status=status_filter)

    status_counts = {
        'new': Order.objects.filter(status='new').count(),
        'processing': Order.objects.filter(status='processing').count(),
        'shipped': Order.objects.filter(status='shipped').count(),
        'delivered': Order.objects.filter(status='delivered').count(),
        'cancelled': Order.objects.filter(status='cancelled').count(),
    }

    return render(request, 'orders/operator_panel.html', {
        'orders': orders,
        'status_filter': status_filter,
        'status_counts': status_counts,
        'status_choices': Order.STATUS_CHOICES,
    })


@login_required
def update_order_status(request, pk):
    """Изменение статуса заказа оператором"""
    try:
        profile = request.user.profile
        if not profile.can_manage_orders():
            return render(request, '403.html', status=403)
    except Exception:
        return render(request, '403.html', status=403)

    order = get_object_or_404(Order, pk=pk)

    if request.method == 'POST':
        new_status = request.POST.get('status')
        operator_note = request.POST.get('operator_note', '').strip()
        valid_statuses = [s[0] for s in Order.STATUS_CHOICES]

        if new_status not in valid_statuses:
            messages.error(request, 'Неверный статус.')
        else:
            old_status = order.get_status_display()
            order.status = new_status
            if operator_note:
                order.operator_note = operator_note
            order.save()

            # Журналируем изменение
            AuditLog.objects.create(
                user=request.user,
                action='ORDER_STATUS',
                model_name='Заказ',
                object_id=order.pk,
                object_repr=str(order),
                old_data=old_status,
                new_data=order.get_status_display(),
            )

            messages.success(request, f'Статус заказа №{order.pk} изменён на «{order.get_status_display()}».')

    return redirect('orders:operator_panel')
