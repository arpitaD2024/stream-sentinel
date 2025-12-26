FROM python:3.9-slim
WORKDIR /app
RUN pip install psutil confluent-kafka
COPY . .
CMD ["python", "agent.py"]