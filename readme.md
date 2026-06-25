# 🚦 NammaFlow - Real-Time Traffic Analytics Platform

## Overview

NammaFlow is a real-time traffic analytics platform that simulates vehicle GPS events across Bangalore and processes them using an event-driven data pipeline built with **Apache Kafka** and **PySpark Structured Streaming**.

The project follows a **Bronze → Silver → Gold** data architecture to ingest, enrich, aggregate, and visualize traffic data on an interactive map using **H3 geospatial indexing**.

---

## Features

* 🚗 Simulates thousands of vehicle GPS events
* 📡 Streams events through Apache Kafka
* ⚡ Processes events using Spark Structured Streaming
* 🥉 Bronze Layer for raw event ingestion
* 🥈 Silver Layer for data enrichment and H3 geospatial indexing
* 🥇 Gold Layer for traffic analytics and congestion detection
* 🗺 Interactive dashboard built with Folium
* 🐳 Dockerized Kafka infrastructure

---

# Architecture

```text
                 Vehicle Simulator
                         │
                         ▼
                  Kafka Producer
                         │
                         ▼
                  Apache Kafka
                         │
                         ▼
          Spark Structured Streaming
                         │
                 Bronze Layer
                         │
                         ▼
                 Silver Layer
         (H3 Geospatial Indexing)
                         │
                         ▼
                  Gold Layer
        (Traffic Aggregation)
                         │
                         ▼
           Interactive Dashboard
```

---

# Tech Stack

| Technology                 | Purpose                 |
| -------------------------- | ----------------------- |
| Python                     | Application Development |
| Apache Kafka               | Event Streaming         |
| PySpark                    | Stream Processing       |
| Spark Structured Streaming | Real-Time Processing    |
| H3                         | Geospatial Indexing     |
| Folium                     | Interactive Maps        |
| Docker                     | Kafka Infrastructure    |
| OSMnx                      | Road Network Generation |
| NetworkX                   | Route Simulation        |

---

# Project Structure

```text
NammaFlow/

├── data/
│   ├── raw/
│   ├── bronze/
│   ├── silver/
│   └── gold/
│
├── infrastructure/
│
├── screenshots/
│
├── src/
│   ├── bronze/
│   ├── common/
│   ├── gold/
│   ├── silver/
│   ├── simulation/
│   ├── streaming/
│   └── visualization/
│
├── tests/
│
├── requirements.txt
└── README.md
```

---

# Data Pipeline

## Vehicle Simulation

Random vehicles are generated with:

* Vehicle ID
* Route
* Speed
* GPS Coordinates
* Timestamp

↓

## Kafka

Each vehicle event is published to the Kafka topic.

↓

## Bronze Layer

Stores raw streaming events exactly as received from Kafka.

↓

## Silver Layer

Data Quality Checks

* Removes invalid records
* Converts timestamps
* Generates H3 cells
* Enriches streaming data

↓

## Gold Layer

Aggregates traffic metrics:

* Vehicle Count
* Average Speed
* Minimum Speed
* Maximum Speed
* Congestion Status

↓

## Dashboard

Visualizes traffic congestion using H3 hexagons.

---

# Dashboard

Each H3 hexagon represents a traffic region.

Color coding:

🟢 Normal Traffic

🟠 Moderate Traffic

🔴 Heavy Traffic

Clicking a hexagon displays:

* H3 Cell
* Vehicle Count
* Average Speed
* Minimum Speed
* Maximum Speed
* Congestion Status

---

# How to Run

## 1. Start Kafka

```bash
docker compose up -d
```

---

## 2. Generate Vehicle Events

```bash
python tests/test_kafka_producer.py
```

---

## 3. Start Bronze Streaming

```bash
python src/bronze/bronze_writer.py
```

---

## 4. Build Silver Layer

```bash
python src/silver/silver_transformer.py
```

---

## 5. Build Gold Layer

```bash
python src/gold/gold_aggregator.py
```

---

## 6. Launch Dashboard

```bash
python src/visualization/traffic_dashboard.py
```

---

# Sample Dashboard

> Add your dashboard screenshots inside the `screenshots/` folder and reference them here.

Example:

```
screenshots/dashboard.png
screenshots/kafka-ui.png
screenshots/project-architecture.png
```

---

# Future Enhancements

* Live dashboard refresh
* Real-time vehicle tracking
* Traffic hotspot detection
* Historical traffic analysis
* Streaming analytics with Spark window functions

---

# Learning Outcomes

This project helped me gain practical experience with:

* Apache Kafka
* Event-driven architectures
* Spark Structured Streaming
* Geospatial analytics using H3
* Medallion (Bronze-Silver-Gold) architecture
* Interactive geospatial visualization
* Docker-based local development

---

#Author
Kumar Ankit
