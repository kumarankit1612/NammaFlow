import os
import folium
import h3
from pyspark.sql import SparkSession


# =====================================================
# PATHS
# =====================================================

BASE_DIR = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "..",
        ".."
    )
)

GOLD_PATH = os.path.join(
    BASE_DIR,
    "data",
    "gold",
    "congestion_metrics"
)

OUTPUT_HTML = os.path.join(
    BASE_DIR,
    "data",
    "gold",
    "traffic_dashboard.html"
)

print(f"GOLD_PATH = {GOLD_PATH}")
print(f"Exists = {os.path.exists(GOLD_PATH)}")


# =====================================================
# COLOR MAPPING
# =====================================================

def get_color(status):

    if status == "HEAVY":
        return "#d73027"

    elif status == "MODERATE":
        return "#fdae61"

    return "#1a9850"


# =====================================================
# SPARK
# =====================================================

spark = (
    SparkSession.builder
    .appName("NammaFlow Traffic Dashboard")
    .master("local[*]")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")


# =====================================================
# READ GOLD
# =====================================================

gold_df = spark.read.parquet(GOLD_PATH)

print("\nGold Record Count =", gold_df.count())

rows = gold_df.collect()


# =====================================================
# CREATE MAP
# =====================================================

traffic_map = folium.Map(
    location=[12.9716, 77.5946],
    zoom_start=11,
    tiles="OpenStreetMap"
)


# =====================================================
# DRAW H3 CELLS
# =====================================================

for row in rows:

    try:

        h3_cell = row["h3_cell"]
        vehicle_count = row["vehicle_count"]
        avg_speed = row["avg_speed"]
        min_speed = row["min_speed"]
        max_speed = row["max_speed"]
        congestion_status = row["congestion_status"]

        boundary = h3.cell_to_boundary(h3_cell)

        polygon = [
            [lat, lon]
            for lat, lon in boundary
        ]

        popup_html = f"""
        <div style="width:260px">

        <h4 style="margin-bottom:8px;">
        🚦 Traffic Analytics
        </h4>

        <table style="width:100%;border-collapse:collapse;">

        <tr>
        <td><b>H3 Cell</b></td>
        <td>{h3_cell}</td>
        </tr>

        <tr>
        <td><b>Vehicles</b></td>
        <td>{vehicle_count}</td>
        </tr>

        <tr>
        <td><b>Average Speed</b></td>
        <td>{avg_speed:.2f} km/h</td>
        </tr>

        <tr>
        <td><b>Minimum Speed</b></td>
        <td>{min_speed} km/h</td>
        </tr>

        <tr>
        <td><b>Maximum Speed</b></td>
        <td>{max_speed} km/h</td>
        </tr>

        <tr>
        <td><b>Status</b></td>
        <td>
        <b style="color:{get_color(congestion_status)};">
        {congestion_status}
        </b>
        </td>
        </tr>

        </table>

        </div>
        """

        popup = folium.Popup(
            popup_html,
            max_width=350
        )

        tooltip = folium.Tooltip(
            f"{congestion_status} Traffic<br>Click for details",
            sticky=True
        )

        folium.Polygon(
            locations=polygon,
            color=get_color(congestion_status),
            weight=2,
            fill=True,
            fill_color=get_color(congestion_status),
            fill_opacity=0.55,
            popup=popup,
            tooltip=tooltip
        ).add_to(traffic_map)

    except Exception as e:

        print(f"Failed for {row['h3_cell']} -> {e}")


# =====================================================
# LEGEND
# =====================================================

legend_html = """
<div style="
position: fixed;
bottom: 40px;
left: 40px;
width: 240px;
background-color:white;
border:2px solid grey;
border-radius:8px;
padding:15px;
font-size:15px;
z-index:9999;
box-shadow:2px 2px 10px rgba(0,0,0,0.3);
">

<h3 style="margin-top:0;">
NammaFlow Traffic Dashboard
</h3>

<div style="margin-top:12px;">

<span style="color:#d73027;font-size:18px;">■</span>
Heavy Traffic

<br>

<span style="color:#fdae61;font-size:18px;">■</span>
Moderate Traffic

<br>

<span style="color:#1a9850;font-size:18px;">■</span>
Normal Traffic

</div>

<br>

<small>
Hover to view traffic level.<br>
Click a hexagon for analytics.
</small>

</div>
"""

traffic_map.get_root().html.add_child(
    folium.Element(legend_html)
)


# =====================================================
# SAVE
# =====================================================

traffic_map.save(OUTPUT_HTML)

print("\nDashboard Generated Successfully")
print(OUTPUT_HTML)

spark.stop()