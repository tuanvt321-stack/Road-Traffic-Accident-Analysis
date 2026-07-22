from __future__ import annotations

NUMERIC_FEATURES = [
    "latitude",
    "longitude",
    "hour",
    "number_of_vehicles",
]

CATEGORICAL_FEATURES = [
    "month",
    "day_of_week",
    "police_force",
    "urban_or_rural_area",
    "first_road_class",
    "road_type",
    "speed_limit",
    "trunk_road_flag",
    "junction_detail",
    "junction_control",
    "second_road_class",
    "pedestrian_crossing",
    "light_conditions",
    "weather_conditions",
    "road_surface_conditions",
    "special_conditions_at_site",
    "carriageway_hazards",
]

MODEL_FEATURES = NUMERIC_FEATURES + CATEGORICAL_FEATURES
TARGET = "severe"
