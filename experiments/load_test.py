"""Беттер мен Agent API жылдамдығы. Алдымен seed_load_user.php, сосын src/ қапшығынан: python load_test.py"""
import re
import statistics as st
import time
from datetime import datetime, timedelta, timezone

import requests

BASE = "http://127.0.0.1:8000"
TOKEN = open("load_token.txt", encoding="utf-8").read().strip()


def p95(values):
    values = sorted(values)
    return values[round(0.95 * (len(values) - 1))]


def show(name, ms):
    print(f"{name:24s} орташа {st.mean(ms):6.0f} мс   медиана {st.median(ms):6.0f} мс   p95 {p95(ms):6.0f} мс")


web = requests.Session()
page = web.get(BASE + "/login").text
csrf = re.search(r'name="_token" value="([^"]+)"', page).group(1)
web.post(BASE + "/login", data={"_token": csrf, "email": "load@test.local", "password": "password"})

for path in ("/activity", "/recommendations", "/tasks", "/dashboard", "/timer", "/analytics?days=30", "/analytics?days=90"):
    web.get(BASE + path)
    times = []
    for _ in range(100):
        start = time.perf_counter()
        web.get(BASE + path).raise_for_status()
        times.append((time.perf_counter() - start) * 1000)
    show(path, times)

begin = datetime.now(timezone.utc) - timedelta(days=300)
for title in ("Алғашқы жіберу", "Қайта жіберу"):
    times, accepted, duplicates = [], 0, 0
    for batch in range(50):
        items = [{"app_name": ["Code", "chrome", "WINWORD", "Teams"][i % 4], "duration_sec": 55, "is_idle": False,
                  "started_at": (begin + timedelta(minutes=batch * 500 + i)).strftime("%Y-%m-%dT%H:%M:%SZ")} for i in range(500)]
        start = time.perf_counter()
        r = requests.post(BASE + "/api/agent/activity", json={"items": items},
                          headers={"Authorization": f"Bearer {TOKEN}", "Accept": "application/json"})
        times.append((time.perf_counter() - start) * 1000)
        accepted, duplicates = accepted + r.json()["accepted"], duplicates + r.json()["duplicates"]
    show(title, times)
    print(f"{'':24s} қабылданды {accepted}, қайталанған {duplicates}")
