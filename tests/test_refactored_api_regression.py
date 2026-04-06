#!/usr/bin/env python3
import json
import os
import sys
import time
from pathlib import Path

import requests


API_URL = os.getenv("API_URL", "http://127.0.0.1:8002")
TEST_USER_JSON = f"JOYO_REFACTOR_JSON_{int(time.time())}"
TEST_USER_FORM = f"JOYO_REFACTOR_FORM_{int(time.time())}"
IMAGE_PATH = Path(os.getenv(
    "TEST_IMAGE_PATH",
    "/Users/arpitsingh/Desktop/GitHub Flies/JOYO/Joyo_Frontend/bamboo.jpeg",
))

results: list[dict] = []
critical_failures = 0


def record(name: str, passed: bool, details: str = "", critical: bool = True) -> None:
    global critical_failures
    results.append({"name": name, "passed": passed, "details": details, "critical": critical})
    status = "PASS" if passed else "FAIL"
    print(f"[{status}] {name}")
    if details:
        print(f"       {details}")
    if critical and not passed:
        critical_failures += 1


def request_json(method: str, path: str, **kwargs):
    response = requests.request(method, f"{API_URL}{path}", timeout=60, **kwargs)
    text = response.text
    try:
        payload = response.json()
    except Exception:
        payload = None
    return response, payload, text


print(f"API_URL={API_URL}")
print(f"IMAGE_EXISTS={IMAGE_PATH.exists()}")

resp, data, text = request_json("GET", "/health")
record("health", resp.status_code == 200 and isinstance(data, dict) and data.get("status") == "healthy", text[:300])

resp, data, text = request_json("GET", "/")
record("index", resp.status_code == 200 and isinstance(data, dict) and data.get("name"), text[:300])

resp, data, text = request_json("GET", "/plants/catalog")
record("plant catalog", resp.status_code == 200 and isinstance(data, dict) and data.get("success") is True, text[:300])

json_payload = {
    "user_id": TEST_USER_JSON,
    "plant_type": "bamboo",
    "location": "Mumbai, India",
    "gps_latitude": 19.0760,
    "gps_longitude": 72.8777,
    "nickname": "Refactor JSON Bamboo",
    "name": "Arpit",
    "email": "arpit@example.com",
    "role": "eco_warrior",
}
resp, data, text = request_json("POST", "/plants", json=json_payload)
json_plant_id = data.get("plant_id") if isinstance(data, dict) else None
record(
    "canonical register",
    resp.status_code == 200 and isinstance(data, dict) and data.get("success") is True and data.get("plant_status") == "pending_planting_verification",
    text[:500],
)

for name, path in [
    ("lifecycle", f"/plants/{json_plant_id}/lifecycle"),
    ("events", f"/plants/{json_plant_id}/events"),
    ("details", f"/plants/{json_plant_id}"),
    ("user plants json", f"/plants/user/{TEST_USER_JSON}"),
    ("plant nft read", f"/plants/{json_plant_id}/nft"),
]:
    resp, data, text = request_json("GET", path)
    record(name, resp.status_code == 200 and isinstance(data, dict) and data.get("success") is True, text[:500])

form_payload = {
    "user_id": TEST_USER_FORM,
    "plant_type": "bamboo",
    "location": "Mumbai, India",
    "gps_latitude": "19.0760",
    "gps_longitude": "72.8777",
    "nickname": "Refactor Form Bamboo",
    "name": "Arpit",
    "email": "arpit@example.com",
    "role": "eco_warrior",
}
resp, data, text = request_json("POST", "/plants/register", data=form_payload)
form_plant_id = data.get("plant_id") if isinstance(data, dict) else None
record(
    "legacy register",
    resp.status_code == 200 and isinstance(data, dict) and data.get("success") is True and data.get("points_earned") == 30,
    text[:500],
)

for name, path in [
    ("user points", f"/users/{TEST_USER_FORM}/points"),
    ("user history", f"/users/{TEST_USER_FORM}/history?limit=10"),
    ("user plants form", f"/plants/user/{TEST_USER_FORM}"),
]:
    resp, data, text = request_json("GET", path)
    record(name, resp.status_code == 200 and isinstance(data, dict) and data.get("success") is True, text[:500])

bio_payload = {
    "signature": "refactor_signature_hash",
    "gesture_count": "5",
    "confidence": "91",
}
resp, data, text = request_json("POST", f"/users/{TEST_USER_FORM}/biometric", data=bio_payload)
record("biometric write", resp.status_code == 200 and isinstance(data, dict) and data.get("success") is True, text[:500])
resp, data, text = request_json("GET", f"/users/{TEST_USER_FORM}/biometric")
record("biometric read", resp.status_code == 200 and isinstance(data, dict) and data.get("success") is True, text[:500])

resp, data, text = request_json("GET", "/weather", params={"latitude": 19.0760, "longitude": 72.8777})
record("weather", resp.status_code == 200 and isinstance(data, dict) and data.get("success") is True, text[:500], critical=False)

fraud_files = None
if IMAGE_PATH.exists():
    fraud_files = {"plant_image": (IMAGE_PATH.name, IMAGE_PATH.read_bytes(), "image/jpeg")}
fraud_payload = {
    "plant_type": "bamboo",
    "location": "Mumbai, India",
    "gps_latitude": "19.0760",
    "gps_longitude": "72.8777",
    "trees_planted": "1",
}
resp, data, text = request_json("POST", "/verify/fraud-check", data=fraud_payload, files=fraud_files)
record("fraud check", resp.status_code == 200 and isinstance(data, dict) and "valid" in data, text[:500], critical=False)

if IMAGE_PATH.exists() and form_plant_id:
    image_bytes = IMAGE_PATH.read_bytes()

    planting_files = {"image": (IMAGE_PATH.name, image_bytes, "image/jpeg")}
    planting_data = {"gps_latitude": "19.0760", "gps_longitude": "72.8777"}
    resp, data, text = request_json("POST", f"/plants/{form_plant_id}/planting-photo", files=planting_files, data=planting_data)
    planting_ok = resp.status_code == 200 and isinstance(data, dict) and "success" in data
    record("planting photo", planting_ok, text[:500], critical=False)

    scan_files = {"image": (IMAGE_PATH.name, image_bytes, "image/jpeg")}
    resp, data, text = request_json("POST", f"/plants/{form_plant_id}/health-scan", files=scan_files)
    record("health scan", resp.status_code == 200 and isinstance(data, dict) and data.get("success") is True and "recommendations" in data, text[:500], critical=False)

    remedy_files = {"image": (IMAGE_PATH.name, image_bytes, "image/jpeg")}
    remedy_data = {"remedy_type": "pest_control"}
    resp, data, text = request_json("POST", f"/plants/{form_plant_id}/remedy-apply", files=remedy_files, data=remedy_data)
    remedy_ok = resp.status_code == 200 and isinstance(data, dict) and (data.get("success") in [True, False])
    record("remedy apply", remedy_ok, text[:500], critical=False)

    protection_files = {"image": (IMAGE_PATH.name, image_bytes, "image/jpeg")}
    protection_data = {"protection_type": "fencing"}
    resp, data, text = request_json("POST", f"/plants/{form_plant_id}/protection", files=protection_files, data=protection_data)
    record("protection", resp.status_code == 200 and isinstance(data, dict) and data.get("success") is True, text[:500], critical=False)

    water_files = {"video": ("fake-water.mp4", image_bytes, "video/mp4")}
    water_data = {"gps_latitude": "19.0760", "gps_longitude": "72.8777"}
    resp, data, text = request_json("POST", f"/plants/{form_plant_id}/water", files=water_files, data=water_data)
    water_ok = resp.status_code in [200, 400] and isinstance(data, dict)
    record("watering negative-path", water_ok, text[:500], critical=False)

    resp, data, text = request_json("GET", f"/plants/{form_plant_id}/verification-report")
    report_ok = resp.status_code == 200 and isinstance(data, dict) and data.get("success") is True
    record("verification report", report_ok, text[:500], critical=False)

    complete_files = {"plant_image": (IMAGE_PATH.name, image_bytes, "image/jpeg")}
    complete_data = {
        "user_id": TEST_USER_FORM,
        "plant_type": "bamboo",
        "location": "Mumbai, India",
        "gps_latitude": "19.0760",
        "gps_longitude": "72.8777",
        "trees_planted": "1",
        "biometric_signature": "refactor_signature_hash",
        "gesture_count": "5",
        "gesture_confidence": "91",
    }
    resp, data, text = request_json("POST", "/verify/complete", files=complete_files, data=complete_data)
    complete_ok = resp.status_code == 200 and isinstance(data, dict) and "success" in data and "overall_status" in data
    record("complete verification", complete_ok, text[:500], critical=False)

resp, data, text = request_json("GET", "/stats")
record("stats", resp.status_code == 200 and isinstance(data, dict) and data.get("success") is True, text[:500], critical=False)

resp, data, text = request_json("GET", "/stats/csr")
record("stats csr", resp.status_code == 200 and isinstance(data, dict) and data.get("success") is True, text[:500], critical=False)

print("\nSUMMARY")
print(json.dumps(results, indent=2))

if critical_failures:
    print(f"\nCritical failures: {critical_failures}")
    sys.exit(1)

print("\nNo critical failures detected.")
