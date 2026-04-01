import pandas as pd
import folium
from folium.plugins import MarkerCluster

# Load data
df = pd.read_csv("power_plant_locations.csv")

# Drop rows without coordinates
df = df.dropna(subset=["lat", "lon"])

# Base map
m = folium.Map(location=[23.7, 120.9], zoom_start=7, tiles="CartoDB Positron")

marker_cluster = MarkerCluster().add_to(m)

# Icon sets by type (auto-expandable; you can edit these)
icon_lookup = {
    "Gas":       ("fire", "red"),
    "LNG":       ("cloud", "blue"),
    "Solar":     ("sun", "orange"),
    "Wind":      ("flag", "green"),
    "Nuclear":   ("radiation", "purple"),   # radiation symbol isn't default, but we'll use a placeholder icon
    "Hydro":     ("tint", "cadetblue"),
    "Geothermal":("leaf", "darkgreen"),
}

# Fall-back icon if new types appear
default_icon = ("circle", "gray")

for _, row in df.iterrows():
    plant_type = row["type"]
    icon_name, icon_color = icon_lookup.get(plant_type, default_icon)

    popup_text = f"""
    <b>{row['name']}</b><br>
    Type: {row['type']}<br>
    Capacity (MW): {row['capacity_mw']}<br>
    {row['notes'] if isinstance(row['notes'], str) else ""}
    """

    folium.Marker(
        location=[row["lat"], row["lon"]],
        popup=popup_text,
        tooltip=row["name"],
        icon=folium.Icon(icon=icon_name, color=icon_color, prefix="fa")
    ).add_to(marker_cluster)

m.save("taiwan_power_infrastructure_map_icons.html")
print("✅ Saved: taiwan_power_infrastructure_map_icons.html")