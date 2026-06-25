import folium

m = folium.Map(
    location=[12.9716, 77.5946],
    zoom_start=11,
    tiles="CartoDB Positron"
)

m.save("bangalore_map.html")