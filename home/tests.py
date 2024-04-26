import datetime
from django.test import TestCase
from django.utils import timezone
from .models import Content


# Create your tests here.
class ContentModelTests(TestCase):
    def test_content_get_method(self):
        time = timezone.now() + datetime.timedelta(days=30)
        future_content = Content(created=time)
        self.assertIs(future_content.was_published_recently(), False)

    def test_was_published_recently_with_old_content(self):
        """
            was_published_recently() returns False for questions whose pub_date
            is older than 1 day.
            """
        time = timezone.now() - datetime.timedelta(days=1, seconds=1)
        old_content = Content(created=time)
        self.assertIs(old_content.was_published_recently(), False)

    def test_was_published_recently_with_recent_content(self):
        """
            was_published_recently() returns True for questions whose pub_date
            is within the last day.
            """
        time = timezone.now() - datetime.timedelta(hours=23, minutes=59, seconds=59)
        recent_content = Content(created=time)
        self.assertIs(recent_content.was_published_recently(), True)
