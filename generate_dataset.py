import pandas as pd
import numpy as np
import random

random.seed(42)
np.random.seed(42)

data = []

# -----------------------------------------------
# NORMAL
# -----------------------------------------------
for _ in range(1000):
    scenario = random.choice(["idle", "browsing", "streaming", "voip"])

    if scenario == "idle":
        rssi = np.random.normal(-52, 12)
        packet_rate = np.random.normal(50, 30)
        deauth_count = np.random.poisson(1)
        channel_util = np.random.normal(15, 10)
        beacon_rate = np.random.normal(100, 8)
        probe_requests = np.random.poisson(3)

    elif scenario == "browsing":
        rssi = np.random.normal(-55, 14)
        packet_rate = np.random.normal(280, 120)
        deauth_count = np.random.poisson(2)
        channel_util = np.random.normal(35, 18)
        beacon_rate = np.random.normal(100, 8)
        probe_requests = np.random.poisson(4)

    elif scenario == "streaming":
        # HIGH packet rate — heavily overlaps with attacks
        rssi = np.random.normal(-58, 12)
        packet_rate = np.random.normal(950, 250)
        deauth_count = np.random.poisson(2)
        channel_util = np.random.normal(72, 15)
        beacon_rate = np.random.normal(100, 8)
        probe_requests = np.random.poisson(3)

    elif scenario == "voip":
        rssi = np.random.normal(-60, 15)
        packet_rate = np.random.normal(420, 150)
        deauth_count = np.random.poisson(3)
        channel_util = np.random.normal(48, 20)
        beacon_rate = np.random.normal(100, 8)
        probe_requests = np.random.poisson(5)

    data.append({
        "rssi": round(float(np.clip(rssi, -95, -20)), 2),
        "packet_rate": round(float(np.clip(packet_rate, 10, 2000)), 2),
        "deauth_count": int(np.clip(deauth_count, 0, 30)),
        "channel_utilization": round(float(np.clip(channel_util, 5, 99)), 2),
        "beacon_rate": round(float(np.clip(beacon_rate, 60, 140)), 2),
        "probe_requests": int(np.clip(probe_requests, 0, 30)),
        "label": "normal"
    })

# -----------------------------------------------
# DEAUTH ATTACK
# -----------------------------------------------
for _ in range(500):
    attack_type = random.choice(["stealth", "aggressive", "burst"])

    if attack_type == "stealth":
        # Barely distinguishable from normal
        rssi = np.random.normal(-60, 14)
        packet_rate = np.random.normal(400, 150)
        deauth_count = np.random.normal(15, 8)
        channel_util = np.random.normal(50, 20)
        beacon_rate = np.random.normal(92, 12)
        probe_requests = np.random.normal(10, 5)

    elif attack_type == "aggressive":
        rssi = np.random.normal(-75, 14)
        packet_rate = np.random.normal(1600, 400)
        deauth_count = np.random.normal(80, 30)
        channel_util = np.random.normal(85, 12)
        beacon_rate = np.random.normal(78, 18)
        probe_requests = np.random.normal(28, 8)

    elif attack_type == "burst":
        rssi = np.random.normal(-68, 16)
        packet_rate = np.random.normal(900, 400)
        deauth_count = np.random.normal(40, 25)
        channel_util = np.random.normal(68, 22)
        beacon_rate = np.random.normal(86, 15)
        probe_requests = np.random.normal(18, 8)

    data.append({
        "rssi": round(float(np.clip(rssi, -95, -20)), 2),
        "packet_rate": round(float(np.clip(packet_rate, 10, 3000)), 2),
        "deauth_count": int(np.clip(deauth_count, 0, 150)),
        "channel_utilization": round(float(np.clip(channel_util, 5, 99)), 2),
        "beacon_rate": round(float(np.clip(beacon_rate, 50, 140)), 2),
        "probe_requests": int(np.clip(probe_requests, 0, 60)),
        "label": "deauth_attack"
    })

# -----------------------------------------------
# ROGUE AP
# -----------------------------------------------
for _ in range(500):
    variant = random.choice(["evil_twin", "honeypot", "misconfigured"])

    if variant == "evil_twin":
        # Almost identical to normal — hardest case
        rssi = np.random.normal(-51, 12)
        packet_rate = np.random.normal(320, 130)
        deauth_count = np.random.normal(6, 5)
        channel_util = np.random.normal(55, 20)
        beacon_rate = np.random.normal(104, 10)
        probe_requests = np.random.normal(14, 6)

    elif variant == "honeypot":
        rssi = np.random.normal(-44, 10)
        packet_rate = np.random.normal(180, 80)
        deauth_count = np.random.normal(4, 4)
        channel_util = np.random.normal(40, 15)
        beacon_rate = np.random.normal(110, 10)
        probe_requests = np.random.normal(22, 7)

    elif variant == "misconfigured":
        rssi = np.random.normal(-65, 16)
        packet_rate = np.random.normal(580, 220)
        deauth_count = np.random.normal(10, 8)
        channel_util = np.random.normal(65, 22)
        beacon_rate = np.random.normal(118, 14)
        probe_requests = np.random.normal(19, 7)

    data.append({
        "rssi": round(float(np.clip(rssi, -95, -20)), 2),
        "packet_rate": round(float(np.clip(packet_rate, 10, 2000)), 2),
        "deauth_count": int(np.clip(deauth_count, 0, 40)),
        "channel_utilization": round(float(np.clip(channel_util, 5, 99)), 2),
        "beacon_rate": round(float(np.clip(beacon_rate, 60, 140)), 2),
        "probe_requests": int(np.clip(probe_requests, 0, 60)),
        "label": "rogue_ap"
    })

# -----------------------------------------------
# Save
# -----------------------------------------------
df = pd.DataFrame(data)
df = df.sample(frac=1).reset_index(drop=True)
df.to_csv("wifi_dataset.csv", index=False)

print("Dataset created:", len(df), "rows")
print("\nClass distribution:")
print(df["label"].value_counts())
print("\nFeature means per class:")
print(df.groupby("label")[["rssi","packet_rate","deauth_count","channel_utilization"]].mean().round(2))