"""
В этом файле будет ваше Flask-приложение
"""
from celery import group, chain
from celery.result import GroupResult
from flask import Flask, request, jsonify
import logging
import os

from celery_tasks import process_image_blur_celery, send_single_email
from image import create_zip_file
from celery_config import celery
from db_models import Base, engine
from mail import send_email
from db_models import session, Receiver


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
    session.add(Receiver(email=receiver_email))
    session.commit()

    files_loaded_list_paths = []
    for fi in sv_fls:
        print(f'FILE {fi}')
        COUNT += 1
        saved_path = os.path.abspath(os.path.join('loaded', str(COUNT) + '.jpg'))
        files_loaded_list_paths.append(saved_path)
        fi.save(saved_path)
    for fi_path in files_loaded_list_paths:
        print(fi_path)

    blurred_task_group = group(process_image_blur_celery.s(fi_path) for fi_path in files_loaded_list_paths)
    result_blur = blurred_task_group.apply_async()

    zf = create_zip_file(result_blur.get())
    send_email(zf, receiver_email, result_blur.id)

    return jsonify({'status': 'ok', 'email': receiver_email, 'order_id': result_blur.id}), 202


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
    query = session.query(Receiver).filter(Receiver.email == rec_email, Receiver.subscribe == False).first()
    if not query:
        session.add(Receiver(email=rec_email))
        session.commit()
        msg = 'Спасибо, что подписались! Теперь каждую неделю вам будут приходить письма!'

        send_single_email(rec_email, msg)

        return {'status': 'ok'}
    else:
        return {'error': 'you are still subscribed'}


@app.route('/unsubscribe', methods=['POST'])
def unsubscribe_week_email():
    data = request.get_json()
    rec_email = data['email']
    receiver = session.query(Receiver).filter(Receiver.email == rec_email).first()
    if receiver:
        if receiver.subscribe:
            receiver.subscribe = False
            session.commit()
            msg = 'Жаль, что отписались! Теперь каждую неделю вам не будут приходить письма!'

            send_single_email(rec_email, msg)
            return {'status': 'ok'}
        else:
            return {'error': 'you are still unsubscribed'}

    else:
        return {'error': 'you are not in our list'}




if __name__ == '__main__':
    Base.metadata.create_all(bind=engine)
    app.run(debug=True)