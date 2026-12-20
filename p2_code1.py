"""Satellite Pass Predictor
Predicts the next 24 hours of passes of a satellite over Hyderabad using
orbital data (TLE) from Space-Track.org.

Set your free Space-Track login as environment variables before running:
    export SPACETRACK_USER="your-email"
    export SPACETRACK_PASS="your-password"
"""
import os
import sys
from datetime import timedelta, timezone

import requests
from skyfield.api import EarthSatellite, load, wgs84

SATELLITES = {
    "1": ("METEOR-M2 3", 57166),
    "2": ("METEOR-M2 4", 59051),
    "3": ("ISS", 25544),
}
MIN_ELEVATION_DEG = 10.0
IST = timezone(timedelta(hours=5, minutes=30))
HYDERABAD = wgs84.latlon(17.3850, 78.4867)


def fetch_tle(norad_id):
    """Download the newest TLE for a satellite from Space-Track."""
    user = os.environ.get("SPACETRACK_USER")
    password = os.environ.get("SPACETRACK_PASS")
    if not user or not password:
        sys.exit("Set SPACETRACK_USER and SPACETRACK_PASS first (see the top of this file).")
    session = requests.Session()
    session.post("https://www.space-track.org/ajaxauth/login",
                 data={"identity": user, "password": password})
    url = ("https://www.space-track.org/basicspacedata/query/class/gp/"
           f"NORAD_CAT_ID/{norad_id}/orderby/EPOCH%20desc/limit/1/format/tle")
    text = session.get(url).text.strip()
    lines = text.split("\n")
    if len(lines) < 2:
        sys.exit("No TLE received. Check your login details and internet connection.")
    return lines[0].strip(), lines[1].strip()


def find_passes(name, line1, line2, hours=24):
    """Return a list of passes (rise, peak, set) over Hyderabad."""
    ts = load.timescale()
    satellite = EarthSatellite(line1, line2, name, ts)
    t0 = ts.now()
    t1 = ts.from_datetime(t0.utc_datetime() + timedelta(hours=hours))
    times, events = satellite.find_events(HYDERABAD, t0, t1,
                                          altitude_degrees=MIN_ELEVATION_DEG)
    diff = satellite - HYDERABAD
    passes, current = [], {}
    for t, e in zip(times, events):
        alt, az, _ = diff.at(t).altaz()
        info = {"time": t.astimezone(IST), "alt": alt.degrees, "az": az.degrees}
        if e == 0:
            current = {"rise": info}
        elif e == 1 and current:
            current["peak"] = info
        elif e == 2 and "rise" in current and "peak" in current:
            current["set"] = info
            passes.append(current)
            current = {}
    return passes


def print_passes(name, passes):
    print(f"\nUpcoming {name} passes over Hyderabad (times in IST):")
    print("-" * 60)
    if not passes:
        print("No passes above the minimum elevation in the next 24 hours.")
    for p in passes:
        minutes = (p["set"]["time"] - p["rise"]["time"]).total_seconds() / 60
        print(f"Rise : {p['rise']['time']:%d %b %H:%M:%S}  azimuth {p['rise']['az']:.0f} deg")
        print(f"Peak : {p['peak']['time']:%d %b %H:%M:%S}  elevation {p['peak']['alt']:.0f} deg")
        print(f"Set  : {p['set']['time']:%d %b %H:%M:%S}  azimuth {p['set']['az']:.0f} deg")
        print(f"Duration: {minutes:.1f} min\n")


def main():
    print("Choose a satellite:")
    for key, (name, _) in SATELLITES.items():
        print(f"  {key}: {name}")
    choice = input("Enter choice: ").strip()
    if choice not in SATELLITES:
        sys.exit("Invalid choice.")
    name, norad_id = SATELLITES[choice]
    line1, line2 = fetch_tle(norad_id)
    print_passes(name, find_passes(name, line1, line2))


if __name__ == "__main__":
    main()