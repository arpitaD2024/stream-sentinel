FROM python:3.9-slim
WORKDIR /app
RUN pip install confluent-kafka google-generativeai
COPY . .
CMD ["python", "processor.py"]