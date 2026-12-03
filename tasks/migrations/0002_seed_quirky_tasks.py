from django.db import migrations


TASKS = [
    ("Ask the office fern about its five-year plan", "It keeps looking toward the window.", 2, False),
    ("Teach the toaster to appreciate jazz", "Start with a very mellow saxophone solo.", 1, False),
    ("Audit the moon's suspicious expense claims", "Crater-related travel costs seem unusually high.", 3, False),
    ("Find out who keeps moving the tiny traffic cone", "It has appeared beside three different mugs.", 2, True),
    ("Return the borrowed cloud to the weather", "The sky has sent two increasingly polite reminders.", 2, False),
    ("Give the keyboard a well-deserved vacation", "It has been carrying the whole team.", 1, False),
    ("Ask Tuesday why it feels so long", "Bring snacks in case this becomes a meeting.", 2, False),
    ("Label the mysterious drawer of cables", "One cable may be from a device that no longer exists.", 3, False),
    ("Write a thank-you note to the office microwave", "It has reheated lunch without asking questions.", 1, True),
    ("Check whether the goldfish knows the Wi-Fi password", "The fish has been hovering near the router.", 2, False),
    ("Organize a tiny parade for the stapler", "Attendance is optional but confetti is encouraged.", 1, False),
    ("Investigate the suspiciously optimistic calendar", "It claims Friday is only ten minutes away.", 3, False),
    ("Teach the houseplant how to use video calls", "It keeps turning toward the wall.", 2, True),
    ("Ask the elevator to stop being so dramatic", "The long sigh between floors is unnecessary.", 2, False),
    ("Find a hat for the emergency potato", "The potato has not explained the emergency.", 1, False),
    ("Update the company map with the secret snack shelf", "Mark it as a place of great importance.", 3, False),
    ("Return the library book borrowed by a cardboard box", "The box insists it was for a friend.", 2, False),
    ("Check if the printer is making its own decisions", "It printed a page that just says 'maybe'.", 3, False),
    ("Schedule a listening session with the office clock", "It has been ticking through some things.", 1, True),
    ("Find the other half of the very tiny umbrella", "A cloudless forecast is not a valid excuse.", 2, False),
    ("Ask the vacuum cleaner to lower its voice", "The meeting next door can hear everything.", 1, False),
    ("Make a seating chart for the meeting room chairs", "They have formed a clear social hierarchy.", 2, False),
    ("Investigate who put googly eyes on the fire extinguisher", "It looks concerned about the situation.", 3, False),
    ("Teach the office plant the difference between Monday and Friday", "It seems to perk up near the weekend.", 1, True),
    ("File a bug report with the concept of Tuesday", "Steps to reproduce: wake up, check calendar.", 3, False),
]


def seed_tasks(apps, schema_editor):
    Task = apps.get_model("tasks", "Task")
    Task.objects.using(schema_editor.connection.alias).bulk_create(
        [
            Task(
                title=title,
                description=description,
                priority=priority,
                is_done=is_done,
            )
            for title, description, priority, is_done in TASKS
        ]
    )


class Migration(migrations.Migration):
    dependencies = [
        ("tasks", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_tasks, migrations.RunPython.noop),
    ]
