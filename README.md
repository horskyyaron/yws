# YWS – Yaron Web Services  

This is a project for creating main cloud tools which I can use locally.

This is so I can learn about each and everyone of these tools, get better at backend
and microservices demanded skills.
Create a tool that I can use later for pet projects when needed.
The vision is a config file which I can run like docker compose that will start all of these 
services which I can use in my projects.

## Goal & Master Plan (Local Cloud Platform Project)

## 🎯 Project Goal

To build a fully local, self-contained **mini cloud platform** that replicates the **top 5 most-used cloud services** in modern backend development.  
This project will help deeply understand cloud architectures by **implementing simplified versions** of the core primitives developers rely on in AWS/GCP/Azure — all runnable locally, with no cloud account needed.

The resulting system becomes:
- A **learning platform** for cloud fundamentals  
- A **competitive portfolio project**  
- A **practical toolkit** for experimenting with cloud patterns  
- A demonstration of skills in **TypeScript, Python, Go, Docker, Kubernetes, CI/CD, Terraform, Observability**, and microservices architecture

---

## 🌩️ The Top 5 Cloud Services to Implement (Mini Versions)

### **1. Y3 – Object Storage**
A lightweight S3-style storage service:  
- Create buckets  
- Upload/download/delete objects  
- Retrieve metadata  
- Local filesystem storage  
- HTTP API for object retrieval  

---

### **2. YSQS – Message Queue (SQS/Kafka-like)**
A minimal, production-inspired message queue:  
- Create queues  
- Publish messages  
- Poll messages with visibility timeout  
- Retry and dead-letter queues  

---

### **3. Mini Lambda – Serverless Function Runtime**
A simplified serverless execution environment:  
- Register functions (Python/TS)  
- Invoke via HTTP  
- Trigger on queue messages  
- Lightweight sandboxed executor  

---

### **4. Mini API Gateway – Routing, Auth, Rate-Limit**
A minimal API gateway:  
- Reverse proxy with routing rules  
- API key or token authentication  
- Rate limiting  
- Automatic request logging  

---

### **5. Mini Observability – Logs & Metrics**
A centralized logging + metrics system:  
- Log ingestion  
- Structured logging  
- Log querying  
- Metrics (counters/gauges)  
- Optional Prometheus exporter  

---

## 🧱 Technology Choices

### **Languages**
- **TypeScript** → control-plane services, gateway, queue logic  
- **Python** → function executor runtime  
- **Go (optional)** → metrics or performance-heavy service  

### **Infrastructure Tools**
- **Docker** for containers  
- **docker-compose** for orchestration  
- **Kubernetes (k3d/kind)** later  
- **GitHub Actions** for CI/CD  
- **Terraform** for IaC (optional)  
- **Prometheus & Grafana** for metrics  

Everything runs **locally** by default.

---

## 🗂️ Repository Structure

```
yws/
├─ docker-compose.yml
├─ package.json
├─ pyproject.toml
├─ go.mod
│
├─ services/
│  ├─ mini-s3/
│  ├─ mini-queue/
│  ├─ mini-lambda-registry/
│  ├─ mini-gateway/
│  ├─ mini-observability/
│  └─ metrics-go/
│
├─ executor/
│  └─ python/
│     ├─ runtime/
│     └─ functions/
│
├─ cli/
│  └─ src/
│
└─ docs/
   ├─ architecture.md
   └─ roadmap.md
```

---

## 🚀 High-Level Roadmap (Phases)

### **Phase 1 — Foundations**
- Monorepo setup  
- Docker + docker-compose  
- Health endpoints  
- Logging utilities  

### **Phase 2 — Mini S3**
- Bucket/object CRUD  
- File streaming  
- Metadata support  

### **Phase 3 — Mini Queue**
- Queue APIs  
- Visibility timeout  
- Retry logic  
- Dead-letter queues  

### **Phase 4 — Mini Lambda**
- Function registry service  
- Python executor  
- HTTP + queue triggers  

### **Phase 5 — Mini API Gateway**
- Reversible proxy  
- Routing rules  
- Rate limiting  
- Auth integration  

### **Phase 6 — Observability**
- Log ingestion  
- Log querying  
- Metrics endpoint  
- Optional Prometheus integration  

### **Phase 7 — Optional Enhancements**
- Kubernetes deployment  
- Terraform IaC  
- Go microservice  
- Web UI for observability  

---

## 🏆 Why This Project Is a Competitive Edge

Because you will **rebuild the fundamental building blocks** of the modern cloud:
object storage, async messaging, serverless execution, routing, and observability.

This project demonstrates:
- Strong backend engineering  
- Cloud-native architecture understanding  
- DevOps experience  
- Real distributed systems thinking  
- Polyglot microservices expertise  

---

