import os
import json
import time
from confluent_kafka import Consumer, Producer
import google.generativeai as genai

# 1. Initialize Gemini with API Key
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-1.5-flash')

# 2. Kafka Configuration
kafka_conf = {'bootstrap.servers': os.getenv('KAFKA_BOOTSTRAP', 'redpanda:29092')}

consumer = Consumer({
    **kafka_conf,
    'group.id': 'processor-group',
    'auto.offset.reset': 'latest'
})
producer = Producer(kafka_conf)

consumer.subscribe(['system-metrics'])

print("🧠 AI Stream Processor active using Gemini API Key...")

while True:
    msg = consumer.poll(1.0)
    if msg is None:
        continue
    
    try:
        raw_data = msg.value().decode('utf-8')
        metrics = json.loads(raw_data)
        
        # 3. AI Inference
        prompt = (
            f"Analyze these metrics: {metrics}. "
            "Is there an anomaly? Respond in JSON only: "
            "{'risk_score': 0.0-1.0, 'explanation': 'string'}"
        )

        response = model.generate_content(
            prompt,
            generation_config={"response_mime_type": "application/json"}
        )
        
        ai_result = response.text.strip()
        print(f"AI Result: {ai_result}")
        
        # 4. Publish to Kafka
        producer.produce('ai-predictions', value=ai_result)
        producer.flush()

    except Exception as e:
        print(f"Error: {e}")