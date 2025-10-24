import csv
from django.core.management.base import BaseCommand
from store.models import Product

class Command(BaseCommand):
    help = "Импорт товаров из CSV"

    def add_arguments(self, parser):
        parser.add_argument('csv_file', type=str)

    def handle(self, *args, **options):
        with open(options['csv_file'], newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                Product.objects.create(
                    name=row['name'],
                    price=row['price'],
                    description=row.get('description', ''),
                    image_url=row.get('image_url', '')
                )
        self.stdout.write(self.style.SUCCESS('✅ Импорт завершён'))
