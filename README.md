# Stream Sentinel

**Real-time data streaming demo with telemetry, anomaly injection, and processing**

Stream Sentinel is a real-time streaming demo consisting of three containerized services:

- **Telemetry Agent**: Collects system and application telemetry
- **Anomaly Injector**: Injects anomalies into the data stream for testing and validation
- **Stream Processor**: Processes and analyzes the streaming data

Designed to run on a local VM with Docker, this project demonstrates multi-container orchestration, real-time data flow, and integration with AI/ML tools like Google Cloud AI Platform.

Ideal for demos, learning, and experimentation with streaming architectures.

---

## Folder Structure

```
project/
│
├── telemetry-agent/
│   ├── agent.py
│   └── Dockerfile
│
├── anomaly-injector/
│   ├── injector.py
│   └── Dockerfile
│
├── stream-processor/
│   ├── processor.py
│   └── Dockerfile
│
└── README.md
```

> **Alternative**: Use a single Dockerfile with a build argument to select the script.

---

## Prerequisites

- **Docker** installed on your local machine or VM
- Python 3.9+ installed (for local development)

### Optional: Create Docker Network

If using network communication between containers:

```bash
docker network create stream-net
```

---

## Build Docker Images

### Option 1: Separate Dockerfiles

```bash
# Telemetry Agent
cd telemetry-agent
docker build -t telemetry-agent-image .

# Anomaly Injector
cd ../anomaly-injector
docker build -t anomaly-injector-image .

# Stream Processor
cd ../stream-processor
docker build -t stream-processor-image .
```

### Option 2: Single Dockerfile with Build-Arg

```bash
docker build --build-arg SCRIPT_NAME=agent.py -t telemetry-agent-image .
docker build --build-arg SCRIPT_NAME=injector.py -t anomaly-injector-image .
docker build --build-arg SCRIPT_NAME=processor.py -t stream-processor-image .
```

---

## Run Containers

### Basic Run

```bash
docker run -d --name telemetry-agent telemetry-agent-image
docker run -d --name anomaly-injector anomaly-injector-image
docker run -d --name stream-processor stream-processor-image
```

### With Custom Docker Network

```bash
docker run -d --name telemetry-agent --network stream-net telemetry-agent-image
docker run -d --name anomaly-injector --network stream-net anomaly-injector-image
docker run -d --name stream-processor --network stream-net stream-processor-image
```

---

## Check Logs & Status

```bash
# View running containers
docker ps

# View logs from a specific container
docker logs telemetry-agent
docker logs anomaly-injector
docker logs stream-processor

# Follow logs in real-time
docker logs -f stream-processor

# Stop a container
docker stop <container-name>

# Remove a container
docker rm <container-name>

# Stop and remove all containers
docker stop telemetry-agent anomaly-injector stream-processor
docker rm telemetry-agent anomaly-injector stream-processor
```

---

## Architecture

```
┌─────────────────────┐
│  Telemetry Agent    │
│  (Metrics Collection)│
└──────────┬──────────┘
           │
           │ JSON Stream
           ▼
┌─────────────────────┐
│  Anomaly Injector   │
│  (Data Augmentation)│
└──────────┬──────────┘
           │
           │ Augmented Stream
           ▼
┌─────────────────────┐
│  Stream Processor   │
│  (Analysis & Alerts)│
└─────────────────────┘
```

---

## Features

- ✅ Real-time system and application metrics collection
- ✅ Configurable anomaly injection for testing
- ✅ Stream processing with anomaly detection
- ✅ Containerized microservices architecture
- ✅ JSON-based data streaming
- ✅ Easy Docker deployment

---

## License

MIT License © 2025 

---

## Contributing

Contributions welcome! Please open an issue or submit a pull request.
