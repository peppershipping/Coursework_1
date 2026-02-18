from .models import Category


def categories(request):
    """Передаёт все активные категории в каждый шаблон (для модального окна каталога)."""
    return {
        'all_categories': Category.objects.filter(is_active=True),
    }
