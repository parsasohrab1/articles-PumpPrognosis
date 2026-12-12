#!/usr/bin/env python3
"""Download water-pump sensor CSV (primary) and UCI hydraulic (external)."""
from pathlib import Path
import io, shutil, urllib.request, zipfile
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"; DATA.mkdir(parents=True, exist_ok=True)
sensor = DATA / "sensor.csv"
if not sensor.exists():
    url = "https://github.com/youngsiiimba/pump-sensor-data/raw/main/pump_sensor_data_zipped.zip"
    print("fetch", url)
    req = urllib.request.Request(url, headers={"User-Agent": "pumpprognosis/1.0"})
    blob = urllib.request.urlopen(req, timeout=180).read()
    with zipfile.ZipFile(io.BytesIO(blob)) as zf:
        zf.extract("sensor.csv", DATA)
hyd = DATA / "hydraulic"; hyd.mkdir(exist_ok=True)
if not (hyd / "profile.txt").exists():
    url = "https://archive.ics.uci.edu/static/public/447/condition+monitoring+of+hydraulic+systems.zip"
    print("fetch", url)
    req = urllib.request.Request(url, headers={"User-Agent": "pumpprognosis/1.0"})
    blob = urllib.request.urlopen(req, timeout=300).read()
    with zipfile.ZipFile(io.BytesIO(blob)) as zf:
        for name in ["profile.txt","FS1.txt","FS2.txt","SE.txt","VS1.txt","TS1.txt"]:
            with zf.open(name) as src, open(hyd/name, "wb") as dst:
                shutil.copyfileobj(src, dst)
print("done")
