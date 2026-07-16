FROM python:3.13-alpine

WORKDIR /app

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY app.py /app/app.py
COPY flag.txt /app/flag.txt
COPY files /app/files

EXPOSE 5000

CMD ["python", "/app/app.py"]
