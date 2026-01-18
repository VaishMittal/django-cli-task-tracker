from django.core.management.base import BaseCommand
from tasks.models import Task

class Command(BaseCommand):
    help = "List all tasks"

    def handle(self, *args, **kwargs):
        tasks = Task.objects.all().order_by('due_date')

        if not tasks:
            self.stdout.write("No tasks found.")
            return

        for task in tasks:
            self.stdout.write(
                f"{task.id}. {task.title} | {task.subject} | {task.due_date} | {task.status}"
            )
