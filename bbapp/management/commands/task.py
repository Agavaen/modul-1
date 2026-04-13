from django.core.management.base import BaseCommand
from bbapp.models import Bb

class Command(BaseCommand):
    def handle(self, *args, **kwargs):

        for obj in Bb.objects.all():
            obj.title = f"{obj.title} ({obj.id})"
            obj.save()

        odd_digits = ['1', '3', '5', '7', '9']

        for obj in Bb.objects.all():
            if any(d in obj.title for d in odd_digits):
                obj.delete()

        self.stdout.write("Готово ✔")