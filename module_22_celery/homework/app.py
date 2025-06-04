"""
В этом файле будет ваше Flask-приложение
"""
from celery import Celery, group
from celery.result import GroupResult
from flask import Flask, request, jsonify
import logging
import os

from celery_tasks import process_image_blur_celery as blur_loading
from celery_config import celery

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


if __name__ == '__main__':
    app.run(debug=True)