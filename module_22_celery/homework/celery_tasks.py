"""
В этом файле будут Celery-задачи
"""
import random
import time
from celery import Celery
from PIL import Image, ImageFilter
import os

from celery_config import celery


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


@celery.on_after_configure.connect
def setup_periodic_tasks(sender: Celery, **kwargs):
    ...


@celery.task(name='celery_tasks.check_periodic_stats')
def check_periodic_stats():
    ...


if __name__ == '__main__':
    ...