"""
В этом файле будет ваше Flask-приложение
"""
from celery import Celery, group
from celery.result import GroupResult
from flask import Flask, request, jsonify
import logging
import os

from celery_tasks import process_image_blur_celery as blur_loading
from celery_tasks import send_single_email
from celery_config import celery
from tets_mail_sender import receivers

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

COUNT = 0

app = Flask(__name__)

@app.route('/blur', methods=['POST'])
def process_blurring_images():
    global COUNT
    print(f'COUNT {COUNT}')
    sv_fls = request.files.getlist('files')

    files_loaded_list_paths = []
    for fi in sv_fls:
        print(f'FILE {fi}')
        COUNT += 1
        saved_path = os.path.abspath(os.path.join('loaded', str(COUNT) + '.jpg'))
        files_loaded_list_paths.append(saved_path)
        fi.save(saved_path)

    blur_group = group(
        blur_loading.s(file_pth) for file_pth in files_loaded_list_paths
    )

    result = blur_group.apply_async()
    result.save()

    return jsonify({'group_id': result.id})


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