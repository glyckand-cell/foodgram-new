import csv
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand

from api.models import Ingredient


class Command(BaseCommand):
    help = 'Загружает ингредиенты из data/ingredients.csv'

    def handle(self, *args, **options):
        file_path = Path(settings.BASE_DIR).parent / 'data' / 'ingredients.csv'

        if not file_path.exists():
            self.stderr.write(self.style.ERROR(f'Файл не найден: {file_path}'))
            return

        created_count = 0
        updated_count = 0

        with file_path.open(encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                obj, created = Ingredient.objects.get_or_create(
                    name=row['name'].strip(),
                    measurement_unit=row['measurement_unit'].strip(),
                )
                if created:
                    created_count += 1
                else:
                    updated_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Ингредиенты загружены: создано {created_count}, '
                f'уже существовало {updated_count}'
            )
        )
