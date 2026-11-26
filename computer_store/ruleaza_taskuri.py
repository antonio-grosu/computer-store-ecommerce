import os
import sys
import time

import django
import schedule

from store import tasks

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "computer_store.settings")
django.setup()


def run_scheduler():
    schedule.every(10).seconds.do(tasks.task1)
    schedule.every().day.at("00:00").do(tasks.task2)
    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    try:
        run_scheduler()
    except KeyboardInterrupt:
        print("Scheduler oprit manual.")
        sys.exit()
