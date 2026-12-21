"""Офлайн-буфер сынағы: агенттің нақты коды. desktop-agent қапшығынан: python offline_test.py <токен>"""
import logging
import os
import sys

import agent
import simulate
from storage import Buffer
from sync_client import ApiClient

logging.disable(logging.CRITICAL)
FILE, TOKEN = "offline_test.db", sys.argv[1]
online = ApiClient("http://127.0.0.1:8000", TOKEN)
offline = ApiClient("http://127.0.0.1:8999", TOKEN)        # бұл портта сервер жоқ

if os.path.exists(FILE):
    os.remove(FILE)
buffer = Buffer(FILE)
print("Буферге жазылды:", buffer.add(simulate.history(14)))
print("Сервер өшірулі:", agent.flush_buffer(offline, buffer, 200), "| буферде", buffer.pending_count())
buffer.close()
buffer = Buffer(FILE)
print("Қайта ашқаннан кейін буферде:", buffer.pending_count())
print("Сервер қосулы:", agent.flush_buffer(online, buffer, 200), "| буферде", buffer.pending_count())

buffer.conn.execute("UPDATE sessions SET sent = 0")        # жауап жоғалған жағдай
total = {"accepted": 0, "duplicates": 0}
while rows := buffer.pending(200):
    result = online.send(rows)
    buffer.mark_sent([r["id"] for r in rows])
    for key in total:
        total[key] += result[key]
print("Қайта жіберу:", total)
buffer.close()
os.remove(FILE)
