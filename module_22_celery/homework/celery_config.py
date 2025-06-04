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
        "schedule": crontab(minute='*')
    }
}

celery.conf.timezone = 'Europe/Moscow'