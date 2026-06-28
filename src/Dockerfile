FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir flask redis

ENTRYPOINT ["python", "counter.py"]
 
