import os
import json
import time
import random
import paho.mqtt.client as mqtt
from dotenv import load_dotenv

# --- Load Environment Variables ---
load_dotenv()

# --- Config ---
LOCAL_BROKER = "localhost"
LOCAL_TOPIC = "wifi/metrics"

# --- Local MQTT client setup ---
local_client = mqtt.Client()
local_client.connect(LOCAL_BROKER, 1883)

# --- Data generators ---
def normal():
    scenario = random.choice(["idle", "browsing", "streaming", "voip"])
    if scenario == "streaming":
        return {
            "rssi": round(random.gauss(-58, 7), 2),
            "packet_rate": round(random.gauss(850, 150), 2),
            "deauth_count": max(0, int(random.gauss(0, 1))),
            "channel_utilization": round(random.gauss(65, 10), 2),
            "beacon_rate": round(random.gauss(100, 5), 2),
            "probe_requests": max(0, int(random.gauss(2, 1)))
        }
    return {
        "rssi": round(random.gauss(-52, 8), 2),
        "packet_rate": round(random.gauss(280, 80), 2),
        "deauth_count": max(0, int(random.gauss(0, 1))),
        "channel_utilization": round(random.gauss(35, 12), 2),
        "beacon_rate": round(random.gauss(100, 5), 2),
        "probe_requests": max(0, int(random.gauss(2, 1)))
    }

def deauth_attack():
    return {
        "rssi": round(random.gauss(-78, 10), 2),
        "packet_rate": round(random.gauss(1800, 300), 2),
        "deauth_count": max(0, int(random.gauss(85, 20))),
        "channel_utilization": round(random.gauss(88, 8), 2),
        "beacon_rate": round(random.gauss(80, 15), 2),
        "probe_requests": max(0, int(random.gauss(25, 5)))
    }

def rogue_ap():
    return {
        "rssi": round(random.gauss(-50, 8), 2),
        "packet_rate": round(random.gauss(350, 120), 2),
        "deauth_count": max(0, int(random.gauss(8, 5))),
        "channel_utilization": round(random.gauss(58, 18), 2),
        "beacon_rate": round(random.gauss(108, 8), 2),
        "probe_requests": max(0, int(random.gauss(15, 4)))
    }

# --- Main loop ---
print("Simulator running...")
print("Cycle: 30s Normal → 30s Deauth Attack → 30s Rogue AP → repeat")

start = time.time()

while True:
    elapsed = time.time() - start

    if elapsed < 30:
        data = normal()
        mode = "NORMAL"
    elif elapsed < 60:
        data = deauth_attack()
        mode = "DEAUTH ATTACK"
    elif elapsed < 90:
        data = rogue_ap()
        mode = "ROGUE AP"
    else:
        start = time.time()
        data = normal()
        mode = "NORMAL"

    # Send ONLY to local Mosquitto for Node-RED
    local_client.publish(LOCAL_TOPIC, json.dumps(data))

    print(f"[{mode}] {data}")
    time.sleep(2)