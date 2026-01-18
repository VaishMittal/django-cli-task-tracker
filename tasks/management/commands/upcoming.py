from django.core.management.base import BaseCommand
from tasks.models import Task
from datetime import date

class Command(BaseCommand):
    help = "List upcoming pending tasks"

    def handle(self, *args, **kwargs):
        today = date.today()
        tasks = Task.objects.filter(
            due_date__gte=today,
            status='pending'
        ).order_by('due_date')

        if not tasks:
            self.stdout.write("No upcoming tasks 🎉")
            return

        for task in tasks:
            self.stdout.write(
                f"{task.id}. {task.title} | {task.subject} | Due: {task.due_date}"
            )
