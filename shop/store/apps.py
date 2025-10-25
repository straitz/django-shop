from django.apps import AppConfig
import os

class StoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'store'

    def ready(self):
        from django.conf import settings
        csv_path = os.path.join(settings.BASE_DIR, 'store', 'products.csv')
        if os.path.exists(csv_path):
            from store.management.commands.import_products import Command
            cmd = Command()
            try:
                cmd.handle(csv_path=csv_path)
            except Exception:
                pass