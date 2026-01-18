from django.core.management.base import BaseCommand
from tasks.models import Task

class Command(BaseCommand):
    help = "Mark a task as completed"

    def add_arguments(self, parser):
        parser.add_argument('task_id', type=int)

    def handle(self, *args, **kwargs):
        task_id = kwargs['task_id']

        try:
            task = Task.objects.get(id=task_id)
            task.status = 'completed'
            task.save()
            self.stdout.write(self.style.SUCCESS("Task marked as completed ✅"))
        except Task.DoesNotExist:
            self.stdout.write(self.style.ERROR("Task not found ❌"))
