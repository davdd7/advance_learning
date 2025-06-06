"""
В этом файле будут Celery-задачи
"""

from celery import shared_task, group
from PIL import Image, ImageFilter
import os
from celery_config import celery


from tets_mail_sender import get_active_subscribes, send_message

COUNT = 0

UPLOADS_PATH = os.path.abspath('uploads')

@celery.task(name='tasks.process_image_blur_celery')
def process_image_blur_celery(image_file_name):
    print('НАЧИНАЕТСЯ БЛУРИРОВАНИЕ')
    try:
        with Image.open(image_file_name) as img:
            print('ОТРАБОТАН image.open')
            base_name = os.path.basename(image_file_name)


            output_path = os.path.join(UPLOADS_PATH, f'blured_{base_name}')
            blurred_img = img.filter(ImageFilter.BLUR)

            blurred_img.save(output_path)
        os.remove(image_file_name)
        print(f'ВОЗВРАЩАЕМ ПУТЬ {output_path}')
        return output_path
    except BaseException as e:
        return f'{base_name} EXCEPTION {e}'


@celery.task
def send_message_weekly_at_monday():
    some_msg = 'ЕЖЕНЕДЕЛЬНАЯ РАССЫЛКА!'
    rec_list = get_active_subscribes()
    print(f'RECLIST: {rec_list}')
    print(f'SOME MSG: {some_msg}')
    group_sending = group(send_single_email.s(receiver, some_msg) for receiver in rec_list)
    res = group_sending.apply_async()
    res.save()
    return f'group_id: {res.id}'


@celery.task
def send_single_email(receiver, msg):
    send_message(receiver, msg)
    return f'sent for {receiver}'


if __name__ == '__main__':
    ...