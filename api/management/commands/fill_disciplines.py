from django.core.management.base import BaseCommand
from api.models import Discipline

class Command(BaseCommand):
    help = 'Заполняет базу данных'
    disciplines = ['Математика', 'Русский язык', 'Литература']

    def handle(self, *args, **kwargs):
        for discipline in self.disciplines:
            Discipline.objects.create(discipline=discipline)
