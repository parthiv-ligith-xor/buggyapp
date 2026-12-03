from unittest.mock import patch

from django.test import TestCase
from django.test import RequestFactory
from django.urls import reverse

from . import views
from .models import Task


class TaskBoardTests(TestCase):
    def get_list_context(self, params=None):
        request = RequestFactory().get("/", params or {})
        with patch(
            "tasks.views.render",
            side_effect=lambda _request, _template, context: context,
        ):
            return views.task_list(request)

    def setUp(self):
        Task.objects.all().delete()
        self.open_task = Task.objects.create(
            title="Prepare release", description="Write release notes",
            priority=Task.Priority.HIGH,
        )
        self.done_task = Task.objects.create(
            title="Review design", description="Check the mobile layout",
            priority=Task.Priority.LOW, is_done=True,
        )
        Task.objects.create(
            title="Update handbook", priority=Task.Priority.MEDIUM, is_done=True,
        )

    def test_dashboard_counts_and_percentage(self):
        context = self.get_list_context()

        self.assertEqual(context["open_count"], 1)
        self.assertEqual(context["completed_count"], 2)
        self.assertEqual(context["completion_percent"], 67)

    def test_search_matches_description_without_case_sensitivity(self):
        context = self.get_list_context({"q": "MOBILE"})

        self.assertIn(self.done_task, context["tasks"])
        self.assertNotIn(self.open_task, context["tasks"])

    def test_title_search_is_case_insensitive(self):
        context = self.get_list_context({"q": "REVIEW"})

        self.assertIn(self.done_task, context["tasks"])

    def test_done_status_filter_shows_only_completed_tasks(self):
        context = self.get_list_context({"status": "done"})

        self.assertIn(self.done_task, context["tasks"])
        self.assertNotIn(self.open_task, context["tasks"])

    def test_open_status_filter_shows_only_open_tasks(self):
        context = self.get_list_context({"status": "open"})

        self.assertIn(self.open_task, context["tasks"])
        self.assertNotIn(self.done_task, context["tasks"])

    def test_high_priority_tasks_appear_first(self):
        context = self.get_list_context()

        tasks = list(context["tasks"])
        self.assertLess(tasks.index(self.open_task), tasks.index(self.done_task))

    def test_newer_tasks_appear_first_when_priorities_match(self):
        newer = Task.objects.create(
            title="Send update", priority=Task.Priority.HIGH,
        )
        context = self.get_list_context()

        tasks = list(context["tasks"])
        self.assertLess(tasks.index(newer), tasks.index(self.open_task))

    def test_empty_board_has_zero_completion_percentage(self):
        Task.objects.all().delete()
        context = self.get_list_context()

        self.assertEqual(context["completion_percent"], 0)

    def test_toggle_marks_task_complete(self):
        response = self.client.post(
            reverse("task_toggle", args=[self.open_task.pk])
        )

        self.open_task.refresh_from_db()
        self.assertTrue(self.open_task.is_done)
        self.assertEqual(response.status_code, 302)

    def test_task_can_be_created_from_form(self):
        response = self.client.post(
            reverse("task_create"),
            {
                "title": "Ask the printer to explain itself",
                "description": "It printed a page that says maybe.",
                "priority": Task.Priority.HIGH,
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(response["Location"], reverse("task_list"))
        self.assertTrue(
            Task.objects.filter(
                title="Ask the printer to explain itself",
                priority=Task.Priority.HIGH,
            ).exists()
        )

    def test_task_can_be_deleted(self):
        response = self.client.post(
            reverse("task_delete", args=[self.open_task.pk])
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(response["Location"], reverse("task_list"))
        self.assertFalse(Task.objects.filter(pk=self.open_task.pk).exists())
