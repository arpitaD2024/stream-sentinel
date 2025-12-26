# anomaly-injector/injector.py
import time
import os

def stress_test():
    print("🚨 Injecting Anomaly...")
    end_time = time.time() + 30
    while time.time() < end_time:
        _ = [x**2 for x in range(5000)] # Spike CPU

while True:
    time.sleep(60) # Wait 1 minute
    stress_test()