from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone

from polls.models import Question


class Command(BaseCommand):
    help = "Create a published poll for the HTTP demonstration."

    @transaction.atomic
    def handle(self, *args, **options):
        text = "Which backend framework should we learn?"
        question = Question.objects.filter(question_text=text).first()
        if question is None:
            question = Question.objects.create(
                question_text=text,
                pub_date=timezone.now(),
            )
        choices = [
            question.choice_set.get_or_create(choice_text=text)[0]
            for text in ["Django", "FastAPI", "Flask"]
        ]
        self.stdout.write(f"Poll ID: {question.pk} | Django choice ID: {choices[0].pk}")
