from pathlib import Path

# ============================================================
# Project Root
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

# ============================================================
# GIS
# ============================================================

ROAD_NETWORK_PATH = PROJECT_ROOT / "data" / "raw" / "bangalore_graph.graphml"

# ============================================================
# Data Layers
# ============================================================

BRONZE_PATH = PROJECT_ROOT / "data" / "bronze"

SILVER_PATH = PROJECT_ROOT / "data" / "silver"

GOLD_PATH = PROJECT_ROOT / "data" / "gold"

# ============================================================
# Simulation
# ============================================================

NUMBER_OF_VEHICLES = 100

EVENT_INTERVAL_SECONDS = 5

# ============================================================
# Kafka
# ============================================================

KAFKA_TOPIC = "vehicle_events_v2"

KAFKA_BOOTSTRAP_SERVERS = "localhost:9092"