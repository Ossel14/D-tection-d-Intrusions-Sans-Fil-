import requests

tests = [
    {"name": "Clear normal", "data": {"rssi": -52, "packet_rate": 310, "deauth_count": 0, "channel_utilization": 35, "beacon_rate": 100, "probe_requests": 2}},
    {"name": "Clear deauth", "data": {"rssi": -78, "packet_rate": 1800, "deauth_count": 85, "channel_utilization": 88, "beacon_rate": 80, "probe_requests": 25}},
    {"name": "Clear rogue AP", "data": {"rssi": -50, "packet_rate": 350, "deauth_count": 8, "channel_utilization": 58, "beacon_rate": 108, "probe_requests": 15}},
    {"name": "Ambiguous - streaming looks like attack", "data": {"rssi": -58, "packet_rate": 850, "deauth_count": 0, "channel_utilization": 65, "beacon_rate": 100, "probe_requests": 2}},
    {"name": "Ambiguous - stealth deauth", "data": {"rssi": -65, "packet_rate": 380, "deauth_count": 18, "channel_utilization": 52, "beacon_rate": 95, "probe_requests": 8}},
    {"name": "Ambiguous - evil twin rogue", "data": {"rssi": -50, "packet_rate": 350, "deauth_count": 5, "channel_utilization": 45, "beacon_rate": 102, "probe_requests": 12}},
]

for test in tests:
    r = requests.post("http://localhost:5000/predict", json=test["data"])
    result = r.json()
    print(test["name"])
    print("  Label:", result["label"], "| Confidence:", result["confidence"])
    print()