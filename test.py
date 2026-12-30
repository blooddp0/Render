import requests

r = requests.post("https://license-server-cb0p.onrender.com/verify", json={
    "key": "KEY-1111",
    "device_id": "test"
})

print(r.json())