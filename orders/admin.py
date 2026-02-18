from django.contrib import admin
from .models import Cart, CartItem, Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('product_name', 'price', 'quantity', 'get_total_price')

    @admin.display(description='Сумма')
    def get_total_price(self, obj):
        return f'{obj.get_total_price()} руб.'


class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0
    readonly_fields = ('added_at',)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'status', 'payment_method', 'total_price', 'created_at')
    list_filter = ('status', 'payment_method', 'created_at')
    search_fields = ('user__username', 'user__email', 'delivery_address')
    readonly_fields = ('created_at', 'updated_at', 'total_price')
    ordering = ('-created_at',)
    inlines = [OrderItemInline]

    fieldsets = (
        ('Информация о заказе', {
            'fields': ('user', 'status', 'payment_method', 'total_price')
        }),
        ('Доставка', {
            'fields': ('delivery_address', 'comment')
        }),
        ('Заметки оператора', {
            'fields': ('operator_note',)
        }),
        ('Даты', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    actions = ['set_processing', 'set_shipped', 'set_delivered', 'set_cancelled']

    @admin.action(description='Перевести в статус "В обработке"')
    def set_processing(self, request, queryset):
        updated = queryset.update(status='processing')
        self.message_user(request, f'Статус изменён для {updated} заказов.')

    @admin.action(description='Перевести в статус "Отправлен"')
    def set_shipped(self, request, queryset):
        updated = queryset.update(status='shipped')
        self.message_user(request, f'Статус изменён для {updated} заказов.')

    @admin.action(description='Перевести в статус "Доставлен"')
    def set_delivered(self, request, queryset):
        updated = queryset.update(status='delivered')
        self.message_user(request, f'Статус изменён для {updated} заказов.')

    @admin.action(description='Отменить заказы')
    def set_cancelled(self, request, queryset):
        updated = queryset.update(status='cancelled')
        self.message_user(request, f'Отменено {updated} заказов.')


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('user', 'get_total_items', 'get_total_price', 'updated_at')
    inlines = [CartItemInline]
    readonly_fields = ('created_at', 'updated_at')

    @admin.display(description='Кол-во товаров')
    def get_total_items(self, obj):
        return obj.get_total_items()

    @admin.display(description='Сумма')
    def get_total_price(self, obj):
        return f'{obj.get_total_price()} руб.'
