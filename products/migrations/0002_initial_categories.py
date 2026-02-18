from django.db import migrations


def create_categories(apps, schema_editor):
    Category = apps.get_model('products', 'Category')
    categories = [
        {
            'name': 'Плюшевые игрушки',
            'slug': 'plushevy-igrushki',
            'description': 'Мягкие плюшевые игрушки для детей всех возрастов: медведи, зайцы, собаки и многое другое.',
        },
        {
            'name': 'Машинки',
            'slug': 'mashinki',
            'description': 'Игрушечные машинки, грузовики, автобусы и другой транспорт для маленьких любителей скорости.',
        },
        {
            'name': 'Куклы',
            'slug': 'kukly',
            'description': 'Куклы разных видов и стилей: классические, модные, интерактивные.',
        },
        {
            'name': 'Аниме',
            'slug': 'anime',
            'description': 'Фигурки и игрушки по мотивам популярных аниме-сериалов и манги.',
        },
        {
            'name': 'Мультики',
            'slug': 'multiki',
            'description': 'Игрушки по мотивам любимых мультфильмов и мультсериалов.',
        },
        {
            'name': 'Радиоуправляемые игрушки',
            'slug': 'radioupravlyaemye-igrushki',
            'description': 'Машины, вертолёты, дроны и другие игрушки с дистанционным управлением.',
        },
    ]
    for cat in categories:
        Category.objects.get_or_create(slug=cat['slug'], defaults={
            'name': cat['name'],
            'description': cat['description'],
            'is_active': True,
        })


def delete_categories(apps, schema_editor):
    Category = apps.get_model('products', 'Category')
    slugs = [
        'plushevy-igrushki',
        'mashinki',
        'kukly',
        'anime',
        'multiki',
        'radioupravlyaemye-igrushki',
    ]
    Category.objects.filter(slug__in=slugs).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('products', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_categories, delete_categories),
    ]
