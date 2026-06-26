from datetime import timedelta

from django.core.management.base import BaseCommand
from django.db import connection
from django.utils import timezone

from projects.models import Project, Task


class Command(BaseCommand):
    help = "Wipe and reseed sample projects/tasks."

    def handle(self, *args, **options):
        Task.objects.all().delete()
        Project.objects.all().delete()

        if connection.vendor == "sqlite":
            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT name FROM sqlite_master "
                    "WHERE type='table' AND name='sqlite_sequence'"
                )
                if cursor.fetchone():
                    cursor.execute(
                        "DELETE FROM sqlite_sequence WHERE name IN (%s, %s)",
                        [Project._meta.db_table, Task._meta.db_table],
                    )

        today = timezone.localdate()

        riverside = Project.objects.create(
            name="Riverside Tower - Phase 2",
            client_name="Meridian Construction",
        )
        harbor = Project.objects.create(
            name="Harbor Logistics Warehouse",
            client_name="Blue Dock Industrial",
        )

        tasks = [
            (riverside, "Pour level-3 foundation slab", "Dana", Task.STATUS_IN_PROGRESS, today - timedelta(days=6)),
            (riverside, "Electrical rough-in inspection", "Avi", Task.STATUS_BLOCKED, today - timedelta(days=1)),
            (riverside, "Submit permit renewal", "Dana", Task.STATUS_DONE, today - timedelta(days=4)),
            (riverside, "Site safety walkthrough", "Noa", Task.STATUS_TODO, today),
            (riverside, "Crane lift sign-off", "Dana", Task.STATUS_IN_PROGRESS, today + timedelta(days=2)),
            (riverside, "Order curtain-wall glazing", "Avi", Task.STATUS_TODO, today + timedelta(days=9)),
            (riverside, "Define punch-list template", "Noa", Task.STATUS_TODO, None),
            (harbor, "Grade and compact subbase", "Igor", Task.STATUS_DONE, today - timedelta(days=12)),
            (harbor, "Install loading-dock levelers", "Mira", Task.STATUS_IN_PROGRESS, today - timedelta(days=2)),
            (harbor, "Fire-sprinkler hydro test", "Igor", Task.STATUS_TODO, today + timedelta(days=3)),
            (harbor, "Concrete cure check", "Mira", Task.STATUS_TODO, today + timedelta(days=5)),
            (harbor, "Final client walkthrough", "Mira", Task.STATUS_TODO, today + timedelta(days=21)),
            (riverside, "Demolish existing structure", "Igor", Task.STATUS_DONE, today - timedelta(days=50)),
            (harbor, "Clear and grub site", "Igor", Task.STATUS_DONE, today - timedelta(days=45)),
            (riverside, "Install wayfinding signage", "Avi", Task.STATUS_TODO, today + timedelta(days=30)),
            (harbor, "Landscaping and paving", "Mira", Task.STATUS_TODO, today + timedelta(days=45)),
            (riverside, "Snag-list sign-off", "Noa", Task.STATUS_TODO, today + timedelta(days=60)),
            (harbor, "Warranty period start", "Mira", Task.STATUS_TODO, today + timedelta(days=75)),
        ]

        for project, title, assignee, status, due in tasks:
            Task.objects.create(
                project=project,
                title=title,
                assignee=assignee,
                status=status,
                due_date=due,
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded {Project.objects.count()} projects and "
                f"{Task.objects.count()} tasks (today = {today})."
            )
        )
