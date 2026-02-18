from django.contrib import admin
from .models import AuditLog


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ('timestamp', 'user', 'action', 'model_name', 'object_repr', 'ip_address')
    list_filter = ('action', 'model_name', 'timestamp')
    search_fields = ('user__username', 'model_name', 'object_repr', 'old_data', 'new_data')
    readonly_fields = ('timestamp', 'user', 'action', 'model_name', 'object_id',
                       'object_repr', 'old_data', 'new_data', 'ip_address')
    ordering = ('-timestamp',)
    date_hierarchy = 'timestamp'

    def has_add_permission(self, request):
        return False  # Записи создаются только автоматически

    def has_change_permission(self, request, obj=None):
        return False  # Журнал нельзя редактировать

    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser  # Только суперпользователь может удалять
