import csv
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand

from api.models import Tag


class Command(BaseCommand):
    help = 'Загружает теги из data/tags.csv'

    def handle(self, *args, **options):
        file_path = Path(settings.BASE_DIR).parent / 'data' / 'tags.csv'

        if not file_path.exists():
            self.stderr.write(self.style.ERROR(f'Файл не найден: {file_path}'))
            return

        created_count = 0

        with file_path.open(encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                _, created = Tag.objects.get_or_create(
                    name=row['name'].strip(),
                    slug=row['slug'].strip(),
                )
                if created:
                    created_count += 1

        self.stdout.write(
            self.style.SUCCESS(f'Теги загружены: создано {created_count}')
        )
