"""
В этом файле будут Celery-задачи
"""
import random
import time
from celery import Celery, shared_task, group
from PIL import Image, ImageFilter
import os
from celery.schedules import crontab

from celery_config import celery
from tets_mail_sender import get_active_subscribes, send_message

UPLOADS_PATH = os.path.abspath('uploads')

def get_group_id_stats(group_id: str):
    ...


@celery.task(name='celery_tasks.process_image_blur_celery')
def process_image_blur_celery(image_file_name):
    # time.sleep(5)

    try:
        with Image.open(image_file_name) as img:
            base_name = os.path.basename(image_file_name)

            output_path = os.path.join(UPLOADS_PATH, f'blured_{base_name}')
            blurred_img = img.filter(ImageFilter.BLUR)

            blurred_img.save(output_path)
        os.remove(image_file_name)

        return f'{image_file_name} BLURED LOADED'
    except BaseException as e:
        return f'{base_name} EXCEPTION {e}'


# @celery.on_after_configure.connect
# def setup_periodic_tasks(sender: Celery, **kwargs):
#     sender.add_periodic_task(
#         crontab(hour=16, minute=39, day_of_week=2),
#         send_message_weekly_at_monday.s()
#     )


# Это я просто отправляю без предварительной аутентификации и групповой отправки
@shared_task
def send_message_weekly_at_monday():
    some_msg = 'ЕЖЕНЕДЕЛЬНАЯ РАССЫЛКА!'
    rec_list = get_active_subscribes()
    print(f'RECLIST: {rec_list}')
    print(f'SOME MSG: {some_msg}')
    group_sending = group(send_single_email.s(receiver, some_msg) for receiver in rec_list)
    res = group_sending.apply_async()
    res.save()
    return f'group_id: {res.id}'


@shared_task
def send_single_email(receiver, msg):
    send_message(receiver, msg)
    return f'sent for {receiver}'





if __name__ == '__main__':
    ...