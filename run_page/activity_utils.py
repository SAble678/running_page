from collections import namedtuple
from datetime import datetime, timedelta


def make_activity_dict(
    activity_id,
    name,
    sport_type,
    start_date,
    end_date,
    start_date_local,
    end_date_local,
    distance,
    moving_time,
    elapsed_time,
    average_heartrate=None,
    polyline_str="",
    start_latlng=None,
    elevation_gain=None,
    location_country=None,
    source=None,
    subtype=None,
    run_map_factory=None,
    average_speed=None,
):
    """
    Build the standard activity dict used across all sync providers.

    *run_map_factory* should be ``config.run_map`` (a namedtuple constructor).
    If not provided the map field is set to ``None``.

    *average_speed* overrides the auto-computed ``distance / moving_time`` if
    the provider uses a different formula (e.g. ms-based times).
    """
    if average_speed is None:
        average_speed = distance / moving_time.total_seconds() if moving_time.total_seconds() > 0 else 0

    d = {
        "id": int(activity_id),
        "name": name,
        "type": sport_type,
        "subtype": subtype if subtype else sport_type,
        "start_date": datetime.strftime(start_date, "%Y-%m-%d %H:%M:%S"),
        "end": datetime.strftime(end_date, "%Y-%m-%d %H:%M:%S"),
        "start_date_local": datetime.strftime(start_date_local, "%Y-%m-%d %H:%M:%S"),
        "end_local": datetime.strftime(end_date_local, "%Y-%m-%d %H:%M:%S"),
        "length": distance,
        "average_heartrate": int(average_heartrate) if average_heartrate else None,
        "map": run_map_factory(polyline_str) if run_map_factory else None,
        "start_latlng": start_latlng,
        "distance": distance,
        "moving_time": moving_time,
        "elapsed_time": elapsed_time,
        "average_speed": average_speed,
        "elevation_gain": elevation_gain,
        "location_country": location_country,
    }
    if source is not None:
        d["source"] = source
    return d


def make_activity_namedtuple(activity_dict):
    """Convert an activity dict (from ``make_activity_dict``) to a namedtuple."""
    return namedtuple("x", activity_dict.keys())(*activity_dict.values())
