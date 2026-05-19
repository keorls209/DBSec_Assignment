FROM python:3.9-slim

WORKDIR /app

RUN pip install flask pymysql requests cryptography

COPY src/ /app/

EXPOSE 5000

CMD ["python", "app.py"]