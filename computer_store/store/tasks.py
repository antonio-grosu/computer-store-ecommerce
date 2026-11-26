import os

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "computer_store.settings")
django.setup()

from django.utils import timezone

from .models import Produs


def task1():
    print(f"Hello")


def task2():
    print("Alt task")
