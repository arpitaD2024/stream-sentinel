import psutil
import json
import time
import os
from confluent_kafka import Producer

# Configuration for internal Redpanda (no auth needed)
conf = {
    'bootstrap.servers': os.getenv('KAFKA_BOOTSTRAP', 'redpanda:29092'),
    'client.id': 'telemetry-agent'
}

producer = Producer(conf)

def delivery_report(err, msg):
    if err is not None:
        print(f"Message delivery failed: {err}")
    else:
        print(f"Message delivered to {msg.topic()} [{msg.partition()}]")

print("🚀 Telemetry Agent started...")

while True:
    try:
        # Collect real metrics
        data = {
            "container": "telemetry-agent",
            "cpu": psutil.cpu_percent(interval=1),
            "memory": psutil.virtual_memory().percent,
            "timestamp": time.strftime('%Y-%m-%d %H:%M:%S')
        }
        
        # Produce message
        producer.produce(
            'system-metrics', 
            value=json.dumps(data), 
            callback=delivery_report
        )
        producer.flush()
        
        print(f"Sent: {data}")
        time.sleep(2)
        
    except Exception as e:
        print(f"Error in telemetry loop: {e}")
        time.sleep(5)