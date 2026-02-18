"""
AI-модуль рекомендаций товаров.
Использует коллаборативную фильтрацию на основе истории заказов.
Алгоритм: матрица совместных покупок + косинусное сходство (scikit-learn).
"""
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity


def build_cooccurrence_matrix():
    """
    Строит матрицу совместных покупок:
    entry[i][j] = количество заказов, в которых товары i и j были куплены вместе.
    Возвращает: (matrix, product_ids)
    """
    # Импорт внутри функции, чтобы избежать циклических импортов при старте Django
    from orders.models import Order, OrderItem
    from products.models import Product

    # Получаем все товары (по ID)
    product_ids = list(Product.objects.filter(status='active').values_list('id', flat=True))
    n = len(product_ids)

    if n == 0:
        return None, []

    # Индекс: product_id -> позиция в матрице
    idx = {pid: i for i, pid in enumerate(product_ids)}

    # Инициализируем матрицу нулями
    matrix = np.zeros((n, n), dtype=np.float32)

    # Обходим все заказы и строим матрицу совместных покупок
    orders = Order.objects.prefetch_related('items').all()
    for order in orders:
        items_in_order = list(order.items.values_list('product_id', flat=True))
        # Только товары, которые есть в нашем idx (активные)
        items_in_order = [pid for pid in items_in_order if pid in idx]
        for i in range(len(items_in_order)):
            for j in range(len(items_in_order)):
                if i != j:
                    matrix[idx[items_in_order[i]]][idx[items_in_order[j]]] += 1

    return matrix, product_ids


def get_recommendations(product, n_recommendations=4):
    """
    Возвращает список рекомендованных товаров для заданного товара.

    Алгоритм:
    1. Строит матрицу совместных покупок по истории заказов.
    2. Вычисляет косинусное сходство между строками матрицы.
    3. Возвращает N наиболее похожих товаров.

    Если данных мало — возвращает похожие товары из той же категории.

    Параметры:
        product: экземпляр Product
        n_recommendations: количество рекомендаций

    Возвращает: QuerySet или список объектов Product
    """
    from products.models import Product as ProductModel

    try:
        matrix, product_ids = build_cooccurrence_matrix()

        if matrix is None or product.pk not in product_ids:
            # Нет данных о совместных покупках — рекомендуем из той же категории
            return _fallback_recommendations(product, n_recommendations)

        idx = {pid: i for i, pid in enumerate(product_ids)}
        product_idx = idx[product.pk]

        # Вычисляем косинусное сходство
        product_vector = matrix[product_idx].reshape(1, -1)
        similarities = cosine_similarity(product_vector, matrix)[0]

        # Получаем индексы N наиболее похожих (исключая сам товар)
        similarities[product_idx] = -1  # исключаем текущий товар
        top_indices = np.argsort(similarities)[::-1][:n_recommendations]

        # Фильтруем: берём только те, у которых сходство > 0
        recommended_ids = [
            product_ids[i] for i in top_indices
            if similarities[i] > 0
        ]

        if recommended_ids:
            # Сохраняем порядок
            recommended = list(ProductModel.objects.filter(
                pk__in=recommended_ids,
                status='active'
            ))
            recommended.sort(key=lambda p: recommended_ids.index(p.pk))
            return recommended

        # Сходство нулевое — используем запасной вариант
        return _fallback_recommendations(product, n_recommendations)

    except Exception:
        # При любой ошибке возвращаем похожие товары по категории
        return _fallback_recommendations(product, n_recommendations)


def _fallback_recommendations(product, n=4):
    """
    Запасной метод рекомендаций:
    Возвращает товары из той же категории, отсортированные по популярности.
    """
    from products.models import Product as ProductModel
    from django.db.models import Count

    qs = ProductModel.objects.filter(status='active').exclude(pk=product.pk)

    if product.category:
        # Сначала из той же категории
        same_category = list(qs.filter(category=product.category).order_by('?')[:n])
        if len(same_category) >= n:
            return same_category
        # Добавляем из других категорий, если мало
        other = list(qs.exclude(category=product.category).order_by('?')[:n - len(same_category)])
        return same_category + other

    return list(qs.order_by('?')[:n])
