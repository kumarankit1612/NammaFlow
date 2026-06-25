import folium
import h3

from pyspark.sql import SparkSession
from pyspark.sql.functions import desc


spark = (
    SparkSession.builder
    .appName("Traffic Hotspots")
    .getOrCreate()
)

gold_df = spark.read.parquet(
    "data/gold/congestion_metrics"
)

top_hotspots = (
    gold_df
    .orderBy(desc("vehicle_count"))
    .limit(10)
)

rows = top_hotspots.collect()

traffic_map = folium.Map(
    location=[12.9716, 77.5946],
    zoom_start=11
)

for row in rows:

    h3_cell = row["h3_cell"]

    boundary = h3.cell_to_boundary(
        h3_cell
    )

    polygon = [
        [lat, lon]
        for lat, lon in boundary
    ]

    folium.Polygon(
        locations=polygon,
        color="red",
        fill=True,
        fill_color="red",
        fill_opacity=0.7,
        popup=f"""
        HOTSPOT<br>
        Vehicles: {row['vehicle_count']}<br>
        Avg Speed: {row['avg_speed']}
        """
    ).add_to(traffic_map)

traffic_map.save(
    "data/gold/hotspot_dashboard.html"
)

print(
    "Hotspot Dashboard Generated"
)