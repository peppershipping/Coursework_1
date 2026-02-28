from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Category, Product
from .recommender import get_recommendations


def home_view(request):
    """Главная страница магазина"""
    categories = Category.objects.filter(is_active=True)
    new_products = Product.objects.filter(status='active').select_related('category').order_by('-created_at')[:8]
    bestseller_products = Product.objects.filter(status='active', is_bestseller=True).select_related('category')[:4]
    sale_products = Product.objects.filter(status='active', discount_percent__gt=0).select_related('category')[:4]
    return render(request, 'products/home.html', {
        'categories': categories,
        'new_products': new_products,
        'bestseller_products': bestseller_products,
        'sale_products': sale_products,
    })


def catalog_view(request):
    """Каталог товаров с фильтрами"""
    categories = Category.objects.filter(is_active=True)
    products = Product.objects.filter(status='active').select_related('category')

    # Фильтрация по категории
    category_slug = request.GET.get('category')
    selected_category = None
    if category_slug:
        selected_category = get_object_or_404(Category, slug=category_slug, is_active=True)
        products = products.filter(category=selected_category)

    # Поиск 
    query = request.GET.get('q', '').strip()
    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(brand__icontains=query)
        )

    # Фильтрация по цене
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    if min_price:
        try:
            products = products.filter(price__gte=float(min_price))
        except ValueError:
            pass
    if max_price:
        try:
            products = products.filter(price__lte=float(max_price))
        except ValueError:
            pass

    # Сортировка
    sort = request.GET.get('sort', 'price_desc')

    if sort == 'bestseller':
        products = products.filter(is_bestseller=True).order_by('-created_at')
    elif sort == 'sale':
        products = products.filter(discount_percent__gt=0).order_by('-discount_percent')
    else:
        sort_options = {
            'price_asc': 'price',
            'price_desc': '-price',
            'name': 'name',
            'newest': '-created_at',
        }
        products = products.order_by(sort_options.get(sort, '-created_at'))

    return render(request, 'products/catalog.html', {
        'categories': categories,
        'products': products,
        'selected_category': selected_category,
        'query': query,
        'sort': sort,
        'min_price': min_price or '',
        'max_price': max_price or '',
    })


def product_detail_view(request, pk):
    """Карточка товара с AI-рекомендациями"""
    product = get_object_or_404(Product, pk=pk, status='active')

    # Получаем рекомендации из AI-модуля
    recommendations = get_recommendations(product)

    # Похожие товары из той же категории (запасной вариант)
    if not recommendations and product.category:
        recommendations = Product.objects.filter(
            category=product.category,
            status='active'
        ).exclude(pk=pk)[:4]

    return render(request, 'products/product_detail.html', {
        'product': product,
        'recommendations': recommendations,
    })


@login_required
def product_create_view(request):
    """Добавление нового товара (для операторов и администраторов)"""
    try:
        profile = request.user.profile
        if not profile.can_manage_products():
            messages.error(request, 'У вас нет прав для добавления товаров.')
            return render(request, '403.html', status=403)
    except Exception:
        messages.error(request, 'У вас нет прав для добавления товаров.')
        return render(request, '403.html', status=403)

    categories = Category.objects.filter(is_active=True)

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        category_id = request.POST.get('category')
        description = request.POST.get('description', '').strip()
        price = request.POST.get('price')
        stock = request.POST.get('stock', 0)
        brand = request.POST.get('brand', '').strip()
        age_from = request.POST.get('age_from', 0)
        age_to = request.POST.get('age_to', 99)
        status = request.POST.get('status', 'active')
        image = request.FILES.get('image')

        if not name or not price:
            messages.error(request, 'Название и цена обязательны.')
        else:
            try:
                category = Category.objects.get(pk=category_id) if category_id else None
                product = Product.objects.create(
                    name=name,
                    category=category,
                    description=description,
                    price=float(price),
                    stock=int(stock),
                    brand=brand,
                    age_from=int(age_from),
                    age_to=int(age_to),
                    status=status,
                    image=image,
                )
                messages.success(request, f'Товар «{product.name}» успешно добавлен.')
                return redirect('products:detail', pk=product.pk)
            except Exception as e:
                messages.error(request, f'Ошибка при создании товара: {e}')

    return render(request, 'products/product_form.html', {
        'categories': categories,
        'action': 'create',
    })


@login_required
def product_edit_view(request, pk):
    """Редактирование товара"""
    try:
        profile = request.user.profile
        if not profile.can_manage_products():
            messages.error(request, 'У вас нет прав для редактирования товаров.')
            return render(request, '403.html', status=403)
    except Exception:
        return render(request, '403.html', status=403)

    product = get_object_or_404(Product, pk=pk)
    categories = Category.objects.filter(is_active=True)

    if request.method == 'POST':
        product.name = request.POST.get('name', '').strip()
        category_id = request.POST.get('category')
        product.description = request.POST.get('description', '').strip()
        product.price = request.POST.get('price', product.price)
        product.stock = request.POST.get('stock', product.stock)
        product.brand = request.POST.get('brand', '').strip()
        product.age_from = request.POST.get('age_from', product.age_from)
        product.age_to = request.POST.get('age_to', product.age_to)
        product.status = request.POST.get('status', product.status)
        if request.FILES.get('image'):
            product.image = request.FILES['image']
        if category_id:
            try:
                product.category = Category.objects.get(pk=category_id)
            except Category.DoesNotExist:
                pass
        product.save()
        messages.success(request, f'Товар «{product.name}» успешно обновлён.')
        return redirect('products:detail', pk=product.pk)

    return render(request, 'products/product_form.html', {
        'product': product,
        'categories': categories,
        'action': 'edit',
    })


@login_required
def product_delete_view(request, pk):
    """Удаление товара"""
    try:
        profile = request.user.profile
        if not profile.can_manage_products():
            return render(request, '403.html', status=403)
    except Exception:
        return render(request, '403.html', status=403)

    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        name = product.name
        product.delete()
        messages.success(request, f'Товар «{name}» удалён.')
        return redirect('products:catalog')

    return render(request, 'products/product_confirm_delete.html', {'product': product})
