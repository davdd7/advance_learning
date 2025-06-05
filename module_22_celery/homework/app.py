"""
В этом файле будет ваше Flask-приложение
"""
from celery import group
from celery.result import GroupResult
from flask import Flask, request, jsonify
import logging
import os
from kombu import uuid

from celery_tasks import process_image_blur_celery, send_single_email, test_why
from celery_config import celery
from tets_mail_sender import receivers
from mail import send_email
from image import create_zip_file

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

COUNT = 0

app = Flask(__name__)

@app.route('/image/blur', methods=['POST'])
def process_blurring_images():
    global COUNT
    print(f'COUNT {COUNT}')
    sv_fls = request.files.getlist('files')
    receiver_email = request.form.get('email')
    order_id = uuid()

    files_loaded_list_paths = []
    for fi in sv_fls:
        print(f'FILE {fi}')
        COUNT += 1
        saved_path = os.path.abspath(os.path.join('loaded', str(COUNT) + '.jpg'))
        files_loaded_list_paths.append(saved_path)
        fi.save(saved_path)
    blurred_path_list = []
    for fi_path in files_loaded_list_paths:
        blurred_path_list.append(process_image_blur_celery(fi_path))

    # test_group = group(
    #     test_why.s(fp) for fp in blurred_path_list
    # )
    # result_of_test = test_group.apply_async()
    # result_of_test.save()

    zf = create_zip_file(blurred_path_list)

    send_email(zf, receiver_email, order_id)

    return jsonify({'status': 'ok', 'email': receiver_email, 'res-id': result_of_test.id}), 202


@app.route('/status/<string:group_id>', methods=['GET'])
def get_celery_group_status_by_id(group_id):
    tasks_group = GroupResult.restore(group_id, app=celery)

    if not tasks_group:
        return jsonify({'error': 'group_id not found'}), 404

    completed = sum(1 for task in tasks_group if task.ready())
    total = len(tasks_group)

    if tasks_group.ready():
        status = 'completed'
    elif tasks_group.failed():
        status = 'failed'
    else:
        status = 'processing'

    return jsonify(
        {
            'group_id': group_id,
            'process': f'{completed} / {total}',
            'status': status,
            'completed': completed,
            'total': total
        }
    ), 200


@app.route('/subscribe', methods=['POST'])
def subscribe_for_week_email():
    data = request.get_json()
    rec_email = data['email']
    receivers[rec_email] = True
    msg = 'Спасибо, что подписались! Теперь каждую неделю вам будут приходить письма!'

    send_single_email(rec_email, msg)
    print(f'SUBSCRIBES: {receivers}')
    return {'status': 'ok'}


@app.route('/unsubscribe', methods=['POST'])
def unsubscribe_week_email():
    data = request.get_json()
    rec_email = data['email']
    if not rec_email in receivers:
        return jsonify({
            'error': f'not subscriber with email {rec_email}'
        })
    receivers[rec_email] = False
    msg = 'Жаль, что отписались! Теперь каждую неделю вам не будут приходить письма!'

    send_single_email(rec_email, msg)

    return {'status': 'ok'}



if __name__ == '__main__':
    app.run(debug=True)