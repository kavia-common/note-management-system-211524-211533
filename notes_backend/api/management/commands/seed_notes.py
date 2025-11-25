from django.core.management.base import BaseCommand
from api.models import Note

# PUBLIC_INTERFACE
class Command(BaseCommand):
    """Management command to create a few sample notes if none exist."""
    help = "Create sample notes for local development and testing if the database is empty."

    def handle(self, *args, **options):
        count = Note.objects.count()
        if count > 0:
            self.stdout.write(self.style.WARNING(f"Skipping: {count} notes already exist."))
            return

        samples = [
            {"title": "Welcome to Notes", "content": "This is your first note. Feel free to edit me."},
            {"title": "Shopping List", "content": "Milk, Bread, Eggs, Coffee"},
            {"title": "Ideas", "content": "Build a notes app with search and pagination."},
        ]
        created = 0
        for data in samples:
            Note.objects.create(**data)
            created += 1

        self.stdout.write(self.style.SUCCESS(f"Created {created} sample notes."))
