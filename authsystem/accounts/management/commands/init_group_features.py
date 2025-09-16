from django.core.management.base import BaseCommand
from accounts.models import GroupFeature, SIG_CHOICES

class Command(BaseCommand):
    help = 'Initialize default group features'

    def handle(self, *args, **kwargs):
        for sig, _ in SIG_CHOICES:
            GroupFeature.objects.get_or_create(
                group=sig,
                defaults={
                    'has_records': False,
                    'has_agenda': False,
                    'has_documents': False
                }
            )
            self.stdout.write(
                self.style.SUCCESS(f'Successfully created/updated features for {sig}')
            )
