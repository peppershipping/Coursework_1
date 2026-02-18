from django.contrib import admin
from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}
    ordering = ('name',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'discount_percent', 'stock', 'status', 'is_bestseller', 'brand', 'created_at')
    list_filter = ('status', 'category', 'is_bestseller', 'brand')
    search_fields = ('name', 'brand', 'description')
    list_editable = ('price', 'stock', 'status', 'is_bestseller', 'discount_percent')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-created_at',)

    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'category', 'description', 'brand', 'image')
        }),
        ('Цена и наличие', {
            'fields': ('price', 'discount_percent', 'stock', 'status', 'is_bestseller')
        }),
        ('Возрастная категория', {
            'fields': ('age_from', 'age_to')
        }),
        ('Служебная информация', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    actions = ['mark_active', 'mark_inactive', 'mark_out_of_stock']

    @admin.action(description='Отметить как "Активен"')
    def mark_active(self, request, queryset):
        updated = queryset.update(status='active')
        self.message_user(request, f'Статус изменён на "Активен" для {updated} товаров.')

    @admin.action(description='Отметить как "Неактивен"')
    def mark_inactive(self, request, queryset):
        updated = queryset.update(status='inactive')
        self.message_user(request, f'Статус изменён на "Неактивен" для {updated} товаров.')

    @admin.action(description='Отметить как "Нет в наличии"')
    def mark_out_of_stock(self, request, queryset):
        updated = queryset.update(status='out_of_stock')
        self.message_user(request, f'Статус изменён для {updated} товаров.')
