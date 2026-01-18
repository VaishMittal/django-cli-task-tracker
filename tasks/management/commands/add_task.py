from django.core.management.base import BaseCommand
from tasks.models import Task
from datetime import datetime

class Command(BaseCommand):
    help = "Add a new study task"

    def add_arguments(self, parser):
        parser.add_argument('title', type=str)
        parser.add_argument('subject', type=str)
        parser.add_argument('due_date', type=str)  # YYYY-MM-DD

    def handle(self, *args, **kwargs):
        title = kwargs['title']
        subject = kwargs['subject']
        due_date = datetime.strptime(kwargs['due_date'], '%Y-%m-%d').date()

        Task.objects.create(
            title=title,
            subject=subject,
            due_date=due_date
        )

        self.stdout.write(self.style.SUCCESS("Task added successfully ✅"))
