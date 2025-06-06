from celery import Celery
from celery.schedules import crontab

celery = Celery(
    'tasks',
    broker='redis://localhost:6379/0',
    backend='redis://localhost:6379/0',
    include=['celery_tasks'],
    result_expires=3600
)



celery.conf.beat_schedule = {
    'weekly-email-task': {
        "task": "celery_tasks.send_message_weekly_at_monday",
        "schedule": crontab(hour=8, minute=0, day_of_week=1)
    }
}

celery.conf.timezone = 'Europe/Moscow'