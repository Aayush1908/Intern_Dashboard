from django.core.management.base import BaseCommand
from accounts.models import GroupFeature, SIG_CHOICES

class Command(BaseCommand):
    help = 'Initialize or update features for all SIG groups'

    def handle(self, *args, **options):
        # Define default permissions for each SIG
        sig_defaults = {
            'SIG-1': {
                'has_records': True,
                'has_agenda': True,
                'has_documents': True
            },
            'SIG-2': {
                'has_records': True,
                'has_agenda': True,
                'has_documents': False
            },
            'SIG-3': {
                'has_records': False,
                'has_agenda': False,
                'has_documents': True
            }
        }

        # Create or update each SIG group
        for sig, _ in SIG_CHOICES:
            group_feature, created = GroupFeature.objects.get_or_create(
                group=sig,
                defaults=sig_defaults.get(sig, {
                    'has_records': False,
                    'has_agenda': False,
                    'has_documents': False
                })
            )
            
            if created:
                action = "Created"
            else:
                # Update existing group with default permissions if not already set
                for key, value in sig_defaults.get(sig, {}).items():
                    setattr(group_feature, key, value)
                group_feature.save()
                action = "Updated"
                
            self.stdout.write(
                self.style.SUCCESS(f'{action} features for {sig} successfully.')
            )
