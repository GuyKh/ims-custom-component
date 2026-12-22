import time
from datetime import datetime

night_weather_codes = ["1220", "1250"]


def _is_night_sun(hass, point_in_time=None):
    """Determine if it's night using HA sun service (uses configured location)."""
    if point_in_time is None:
        point_in_time = datetime.now()
    from homeassistant.helpers.sun import is_up
    return not is_up(hass, point_in_time)


def get_hourly_weather_icon(hour, weather_code, strptime="%H:%M", hass=None):
    hourly_weather_code = weather_code
    time_object = time.strptime(hour, strptime)
    is_night = _is_night_sun(hass, time_object) if hass else (
        time_object.tm_hour < 6 or time_object.tm_hour > 20
    )
    if is_night and hourly_weather_code in night_weather_codes:
        hourly_weather_code = hourly_weather_code + "-night"
    return hourly_weather_code
