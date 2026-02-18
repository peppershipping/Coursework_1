from django.db import migrations


def create_products(apps, schema_editor):
    Category = apps.get_model('products', 'Category')
    Product = apps.get_model('products', 'Product')

    products_data = {
        'plushevy-igrushki': [
            {'name': 'Плюшевый медведь Тедди', 'price': '890.00', 'stock': 50, 'brand': 'Michi', 'age_from': 0, 'age_to': 99, 'is_bestseller': True},
            {'name': 'Мягкая игрушка Заяц Ушастик', 'price': '650.00', 'stock': 40, 'brand': 'Fancy', 'age_from': 0, 'age_to': 99},
            {'name': 'Плюшевая собака Дружок', 'price': '750.00', 'stock': 35, 'brand': 'Michi', 'age_from': 1, 'age_to': 99},
            {'name': 'Мягкая игрушка Кот Пушистик', 'price': '720.00', 'stock': 45, 'brand': 'Fancy', 'age_from': 0, 'age_to': 99},
            {'name': 'Плюшевый лев Симба', 'price': '980.00', 'stock': 30, 'brand': 'Disney', 'age_from': 1, 'age_to': 99, 'is_bestseller': True},
            {'name': 'Мягкая игрушка Пингвин Пэдди', 'price': '810.00', 'stock': 25, 'brand': 'Fancy', 'age_from': 0, 'age_to': 99},
            {'name': 'Плюшевый слон Дамбо', 'price': '1100.00', 'stock': 20, 'brand': 'Disney', 'age_from': 1, 'age_to': 99},
            {'name': 'Мягкая игрушка Единорог радужный', 'price': '1350.00', 'stock': 60, 'brand': 'Michi', 'age_from': 3, 'age_to': 99, 'is_bestseller': True, 'discount_percent': 10},
            {'name': 'Плюшевая панда Бэмбу', 'price': '870.00', 'stock': 38, 'brand': 'Fancy', 'age_from': 0, 'age_to': 99},
            {'name': 'Мягкая игрушка Дракон Спайк', 'price': '1200.00', 'stock': 22, 'brand': 'Michi', 'age_from': 2, 'age_to': 99},
        ],
        'mashinki': [
            {'name': 'Металлическая машинка Ferrari', 'price': '490.00', 'stock': 80, 'brand': 'Hot Wheels', 'age_from': 3, 'age_to': 12, 'is_bestseller': True},
            {'name': 'Игрушечный грузовик-самосвал', 'price': '850.00', 'stock': 55, 'brand': 'Tonka', 'age_from': 3, 'age_to': 10},
            {'name': 'Инерционная машинка Полиция', 'price': '320.00', 'stock': 100, 'brand': 'Технопарк', 'age_from': 3, 'age_to': 8},
            {'name': 'Игрушечный автобус городской', 'price': '620.00', 'stock': 45, 'brand': 'Технопарк', 'age_from': 3, 'age_to': 10},
            {'name': 'Машинка-трансформер Оптимус', 'price': '1490.00', 'stock': 30, 'brand': 'Transformers', 'age_from': 5, 'age_to': 14, 'is_bestseller': True},
            {'name': 'Металлический тягач с прицепом', 'price': '1150.00', 'stock': 25, 'brand': 'Hot Wheels', 'age_from': 4, 'age_to': 12},
            {'name': 'Игрушечная скорая помощь', 'price': '580.00', 'stock': 60, 'brand': 'Технопарк', 'age_from': 3, 'age_to': 8},
            {'name': 'Гоночная машина Formula 1', 'price': '760.00', 'stock': 40, 'brand': 'Bburago', 'age_from': 4, 'age_to': 99, 'discount_percent': 15},
            {'name': 'Пожарная машина с лестницей', 'price': '990.00', 'stock': 35, 'brand': 'Технопарк', 'age_from': 3, 'age_to': 10},
            {'name': 'Джип внедорожник Монстр', 'price': '1300.00', 'stock': 28, 'brand': 'Tonka', 'age_from': 4, 'age_to': 12},
        ],
        'kukly': [
            {'name': 'Кукла Барби Модница', 'price': '1290.00', 'stock': 70, 'brand': 'Barbie', 'age_from': 3, 'age_to': 12, 'is_bestseller': True},
            {'name': 'Кукла Baby Born интерактивная', 'price': '3500.00', 'stock': 25, 'brand': 'Zapf Creation', 'age_from': 3, 'age_to': 8, 'is_bestseller': True},
            {'name': 'Кукла LOL Surprise', 'price': '1890.00', 'stock': 60, 'brand': 'LOL', 'age_from': 3, 'age_to': 10, 'discount_percent': 10},
            {'name': 'Кукла Принцесса Золушка', 'price': '990.00', 'stock': 45, 'brand': 'Disney', 'age_from': 3, 'age_to': 10},
            {'name': 'Кукла Моана Disney', 'price': '1100.00', 'stock': 38, 'brand': 'Disney', 'age_from': 3, 'age_to': 10},
            {'name': 'Кукла Enchantimals Лесная Фея', 'price': '1450.00', 'stock': 30, 'brand': 'Mattel', 'age_from': 4, 'age_to': 12},
            {'name': 'Кукла Barbie Космонавт', 'price': '1350.00', 'stock': 42, 'brand': 'Barbie', 'age_from': 3, 'age_to': 12},
            {'name': 'Пупс мягкий с аксессуарами', 'price': '780.00', 'stock': 55, 'brand': 'Zapf Creation', 'age_from': 0, 'age_to': 4},
            {'name': 'Кукла Monster High Дракулаура', 'price': '1750.00', 'stock': 28, 'brand': 'Monster High', 'age_from': 6, 'age_to': 14},
            {'name': 'Кукла Холодное сердце Эльза', 'price': '1200.00', 'stock': 50, 'brand': 'Disney', 'age_from': 3, 'age_to': 10, 'is_bestseller': True},
        ],
        'anime': [
            {'name': 'Фигурка Наруто Узумаки 18 см', 'price': '1490.00', 'stock': 45, 'brand': 'Banpresto', 'age_from': 8, 'age_to': 99, 'is_bestseller': True},
            {'name': 'Фигурка Микаса Аккерман (Атака Титанов)', 'price': '2200.00', 'stock': 30, 'brand': 'Good Smile', 'age_from': 12, 'age_to': 99},
            {'name': 'Фигурка Пикачу Покемон 15 см', 'price': '890.00', 'stock': 80, 'brand': 'Bandai', 'age_from': 6, 'age_to': 99, 'is_bestseller': True},
            {'name': 'Фигурка Луффи One Piece', 'price': '1750.00', 'stock': 35, 'brand': 'Banpresto', 'age_from': 10, 'age_to': 99},
            {'name': 'Фигурка Гоку Dragon Ball Z', 'price': '1950.00', 'stock': 28, 'brand': 'Banpresto', 'age_from': 10, 'age_to': 99, 'discount_percent': 10},
            {'name': 'Фигурка Тоторо Мой сосед Тоторо', 'price': '1300.00', 'stock': 40, 'brand': 'Studio Ghibli', 'age_from': 6, 'age_to': 99, 'is_bestseller': True},
            {'name': 'Фигурка Зеро Ту (Darling in the FranXX)', 'price': '2500.00', 'stock': 20, 'brand': 'Good Smile', 'age_from': 14, 'age_to': 99},
            {'name': 'Фигурка Эдвард Элрик (Стальной алхимик)', 'price': '2100.00', 'stock': 25, 'brand': 'Banpresto', 'age_from': 12, 'age_to': 99},
            {'name': 'Плюшевый Тоторо 30 см', 'price': '1100.00', 'stock': 50, 'brand': 'Studio Ghibli', 'age_from': 3, 'age_to': 99},
            {'name': 'Фигурка Наруто Саске Учиха', 'price': '1650.00', 'stock': 32, 'brand': 'Banpresto', 'age_from': 8, 'age_to': 99},
        ],
        'multiki': [
            {'name': 'Фигурка Микки Маус 20 см', 'price': '990.00', 'stock': 60, 'brand': 'Disney', 'age_from': 3, 'age_to': 99, 'is_bestseller': True},
            {'name': 'Набор фигурок Холодное сердце', 'price': '1490.00', 'stock': 45, 'brand': 'Disney', 'age_from': 3, 'age_to': 10, 'is_bestseller': True},
            {'name': 'Игрушка Губка Боб говорящий', 'price': '1250.00', 'stock': 38, 'brand': 'Nickelodeon', 'age_from': 3, 'age_to': 99},
            {'name': 'Фигурка Маша из «Маша и Медведь»', 'price': '690.00', 'stock': 75, 'brand': 'Сказка', 'age_from': 2, 'age_to': 8},
            {'name': 'Набор фигурок Тачки (Cars)', 'price': '1800.00', 'stock': 30, 'brand': 'Disney Pixar', 'age_from': 3, 'age_to': 10},
            {'name': 'Фигурка Симба Король Лев', 'price': '850.00', 'stock': 50, 'brand': 'Disney', 'age_from': 3, 'age_to': 99},
            {'name': 'Игрушка Дракон Беззубик (Как приручить дракона)', 'price': '1350.00', 'stock': 28, 'brand': 'DreamWorks', 'age_from': 4, 'age_to': 12, 'discount_percent': 10},
            {'name': 'Фигурка Миньон жёлтый говорящий', 'price': '1100.00', 'stock': 42, 'brand': 'Illumination', 'age_from': 3, 'age_to': 99},
            {'name': 'Набор фигурок Щенячий патруль', 'price': '1650.00', 'stock': 55, 'brand': 'Spin Master', 'age_from': 3, 'age_to': 8, 'is_bestseller': True},
            {'name': 'Фигурка Вуди (История игрушек)', 'price': '950.00', 'stock': 40, 'brand': 'Disney Pixar', 'age_from': 3, 'age_to': 99},
        ],
        'radioupravlyaemye-igrushki': [
            {'name': 'Радиоуправляемая машина Ferrari RC', 'price': '2990.00', 'stock': 30, 'brand': 'Rastar', 'age_from': 6, 'age_to': 99, 'is_bestseller': True},
            {'name': 'Квадрокоптер DJI Mini для начинающих', 'price': '8900.00', 'stock': 15, 'brand': 'DJI', 'age_from': 14, 'age_to': 99, 'is_bestseller': True},
            {'name': 'Радиоуправляемый вертолёт X-Fly', 'price': '3500.00', 'stock': 20, 'brand': 'Syma', 'age_from': 8, 'age_to': 99},
            {'name': 'Радиоуправляемый танк Battle Tank', 'price': '4200.00', 'stock': 18, 'brand': 'Heng Long', 'age_from': 8, 'age_to': 99},
            {'name': 'RC Монстр-трак внедорожник 4WD', 'price': '3800.00', 'stock': 25, 'brand': 'Traxxas', 'age_from': 8, 'age_to': 99, 'discount_percent': 15},
            {'name': 'Радиоуправляемый катер Speed Boat', 'price': '2800.00', 'stock': 22, 'brand': 'Syma', 'age_from': 8, 'age_to': 99},
            {'name': 'Гоночный RC-автомобиль Drift King', 'price': '3200.00', 'stock': 28, 'brand': 'Rastar', 'age_from': 8, 'age_to': 99},
            {'name': 'Радиоуправляемый самолёт Falcon', 'price': '5500.00', 'stock': 12, 'brand': 'Volantex', 'age_from': 10, 'age_to': 99},
            {'name': 'RC-краулер Rock Crawler 4x4', 'price': '4800.00', 'stock': 16, 'brand': 'Traxxas', 'age_from': 10, 'age_to': 99},
            {'name': 'Радиоуправляемый робот-трансформер', 'price': '3600.00', 'stock': 20, 'brand': 'Heng Long', 'age_from': 6, 'age_to': 99},
        ],
    }

    for category_slug, items in products_data.items():
        try:
            category = Category.objects.get(slug=category_slug)
        except Category.DoesNotExist:
            continue
        for item in items:
            Product.objects.get_or_create(
                name=item['name'],
                defaults={
                    'category': category,
                    'price': item['price'],
                    'stock': item['stock'],
                    'brand': item.get('brand', ''),
                    'age_from': item.get('age_from', 0),
                    'age_to': item.get('age_to', 99),
                    'is_bestseller': item.get('is_bestseller', False),
                    'discount_percent': item.get('discount_percent', 0),
                    'status': 'active',
                }
            )


def delete_products(apps, schema_editor):
    Product = apps.get_model('products', 'Product')
    names = [
        # Плюшевые игрушки
        'Плюшевый медведь Тедди', 'Мягкая игрушка Заяц Ушастик', 'Плюшевая собака Дружок',
        'Мягкая игрушка Кот Пушистик', 'Плюшевый лев Симба', 'Мягкая игрушка Пингвин Пэдди',
        'Плюшевый слон Дамбо', 'Мягкая игрушка Единорог радужный', 'Плюшевая панда Бэмбу',
        'Мягкая игрушка Дракон Спайк',
        # Машинки
        'Металлическая машинка Ferrari', 'Игрушечный грузовик-самосвал', 'Инерционная машинка Полиция',
        'Игрушечный автобус городской', 'Машинка-трансформер Оптимус', 'Металлический тягач с прицепом',
        'Игрушечная скорая помощь', 'Гоночная машина Formula 1', 'Пожарная машина с лестницей',
        'Джип внедорожник Монстр',
        # Куклы
        'Кукла Барби Модница', 'Кукла Baby Born интерактивная', 'Кукла LOL Surprise',
        'Кукла Принцесса Золушка', 'Кукла Моана Disney', 'Кукла Enchantimals Лесная Фея',
        'Кукла Barbie Космонавт', 'Пупс мягкий с аксессуарами', 'Кукла Monster High Дракулаура',
        'Кукла Холодное сердце Эльза',
        # Аниме
        'Фигурка Наруто Узумаки 18 см', 'Фигурка Микаса Аккерман (Атака Титанов)',
        'Фигурка Пикачу Покемон 15 см', 'Фигурка Луффи One Piece', 'Фигурка Гоку Dragon Ball Z',
        'Фигурка Тоторо Мой сосед Тоторо', 'Фигурка Зеро Ту (Darling in the FranXX)',
        'Фигурка Эдвард Элрик (Стальной алхимик)', 'Плюшевый Тоторо 30 см', 'Фигурка Наруто Саске Учиха',
        # Мультики
        'Фигурка Микки Маус 20 см', 'Набор фигурок Холодное сердце', 'Игрушка Губка Боб говорящий',
        'Фигурка Маша из «Маша и Медведь»', 'Набор фигурок Тачки (Cars)', 'Фигурка Симба Король Лев',
        'Игрушка Дракон Беззубик (Как приручить дракона)', 'Фигурка Миньон жёлтый говорящий',
        'Набор фигурок Щенячий патруль', 'Фигурка Вуди (История игрушек)',
        # Радиоуправляемые
        'Радиоуправляемая машина Ferrari RC', 'Квадрокоптер DJI Mini для начинающих',
        'Радиоуправляемый вертолёт X-Fly', 'Радиоуправляемый танк Battle Tank',
        'RC Монстр-трак внедорожник 4WD', 'Радиоуправляемый катер Speed Boat',
        'Гоночный RC-автомобиль Drift King', 'Радиоуправляемый самолёт Falcon',
        'RC-краулер Rock Crawler 4x4', 'Радиоуправляемый робот-трансформер',
    ]
    Product.objects.filter(name__in=names).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('products', '0003_add_bestseller_discount_fields'),
    ]

    operations = [
        migrations.RunPython(create_products, delete_products),
    ]
