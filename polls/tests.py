import json
from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Question


def create_question(text, days):
    return Question.objects.create(
        question_text=text, pub_date=timezone.now() + timedelta(days=days)
    )


class PublicationTests(TestCase):
    def test_recent_publication(self):
        for hours, expected in [(1, False), (-1, True), (-25, False)]:
            with self.subTest(hours=hours):
                question = Question(pub_date=timezone.now() + timedelta(hours=hours))
                self.assertEqual(question.was_published_recently(), expected)

    def test_empty_index(self):
        response = self.client.get(reverse("polls:index"))
        self.assertContains(response, "No polls are available.")

    def test_future_only_index_is_empty(self):
        create_question("Future poll", 1)
        response = self.client.get(reverse("polls:index"))
        self.assertQuerySetEqual(response.context["latest_question_list"], [])

    def test_index_shows_only_five_latest_published_questions(self):
        published = [create_question(f"Poll {day}", -day) for day in range(1, 7)]
        create_question("Future poll", 1)
        response = self.client.get(reverse("polls:index"))
        self.assertQuerySetEqual(
            response.context["latest_question_list"], published[:5]
        )

    def test_detail_and_results_only_show_published_questions(self):
        future = create_question("Future poll", 1)
        published = create_question("Published poll", -1)
        for route in ["polls:detail", "polls:results"]:
            with self.subTest(route=route):
                self.assertEqual(
                    self.client.get(reverse(route, args=[future.pk])).status_code, 404
                )
                self.assertContains(
                    self.client.get(reverse(route, args=[published.pk])), published
                )


class VoteTests(TestCase):
    def setUp(self):
        self.question = create_question("Which option?", -1)
        self.choice = self.question.choice_set.create(choice_text="Option A")
        self.url = reverse("polls:vote", args=[self.question.pk])

    def test_vote_increments_choice_and_redirects(self):
        response = self.client.post(self.url, {"choice": self.choice.pk})
        self.assertRedirects(
            response, reverse("polls:results", args=[self.question.pk])
        )
        self.choice.refresh_from_db()
        self.assertEqual(self.choice.votes, 1)

    def test_missing_invalid_and_unrelated_choices_are_rejected(self):
        other_question = create_question("Other poll", -1)
        other_choice = other_question.choice_set.create(choice_text="Other option")
        for payload in [{}, {"choice": "invalid"}, {"choice": other_choice.pk}]:
            with self.subTest(payload=payload):
                response = self.client.post(self.url, payload)
                self.assertContains(response, "Select a choice to vote.")
        self.choice.refresh_from_db()
        other_choice.refresh_from_db()
        self.assertEqual(self.choice.votes, 0)
        self.assertEqual(other_choice.votes, 0)

    def test_vote_requires_post(self):
        self.assertEqual(self.client.get(self.url).status_code, 405)

    def test_future_question_cannot_be_voted_on(self):
        question = create_question("Upcoming poll", 1)
        choice = question.choice_set.create(choice_text="Option")
        response = self.client.post(
            reverse("polls:vote", args=[question.pk]), {"choice": choice.pk}
        )
        self.assertEqual(response.status_code, 404)
        choice.refresh_from_db()
        self.assertEqual(choice.votes, 0)


class HelloApiTests(TestCase):
    def test_hello_returns_greeting(self):
        response = self.client.get("/api/hello/", {"name": "Ali"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(json.loads(response.content), {"message": "Hello, Ali!"})

    def test_hello_missing_name_returns_400(self):
        response = self.client.get("/api/hello/")
        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            json.loads(response.content),
            {"error": "name parameter is required"},
        )

    def test_hello_blank_name_returns_400(self):
        for value in ["", "   ", "\t\n"]:
            with self.subTest(value=repr(value)):
                response = self.client.get("/api/hello/", {"name": value})
                self.assertEqual(response.status_code, 400)
                self.assertEqual(
                    json.loads(response.content),
                    {"error": "name parameter is required"},
                )
