import os
from django.core.management.base import BaseCommand
from kruzky.models import Veduci, Kruzok
from django.conf import settings  # <- použi nastavenia projektu

class Command(BaseCommand):
    help = 'Import veducich a kruzkov z textakov'

    def handle(self, *args, **kwargs):
        # BASE_DIR = cesta k priečinku s manage.py
        BASE_DIR = settings.BASE_DIR

        veduci_file = os.path.join(BASE_DIR, 'veduci.txt')
        kruzky_file = os.path.join(BASE_DIR, 'kruzky.txt')

        # --- Import veducich ---
        with open(veduci_file, encoding='utf-8') as f:
            for line in f:
                meno, email = line.strip().split(";")
                Veduci.objects.get_or_create(
                    email=email,
                    defaults={"meno": meno}
                )

        # --- Import kruzkov ---
        with open(kruzky_file, encoding='utf-8') as f:
            for line in f:
                nazov, den, miestnost, email = line.strip().split(";")
                try:
                    veduci = Veduci.objects.get(email=email)
                except Veduci.DoesNotExist:
                    print(f"Veduci s emailom {email} neexistuje! Preskakujem...")
                    continue

                Kruzok.objects.get_or_create(
                    nazov=nazov,
                    veduci=veduci,
                    defaults={
                        "den": den,
                        "miestnost": miestnost
                    }
                )

        print("Import hotový ✅")