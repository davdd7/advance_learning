FROM python:3-alpine

COPY requirements.txt /tmp/requirements.txt

RUN pip install -r /tmp/requirements.txt

COPY generator.py /var/app/generator.py

CMD python /var/app/generator.py