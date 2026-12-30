from flask import Flask, request, jsonify
import uuid

app = Flask(__name__)

# mini “database” en mémoire (tu peux remplacer par MongoDB plus tard)
db = {}

@app.route("/create_key", methods=["GET"])
def create_key():
    key = str(uuid.uuid4()).upper()
    db[key] = {
        "device_id": None
    }
    return jsonify({"key": key})


@app.route("/verify", methods=["POST"])
def verify():
    data = request.json

    key = data.get("key")
    device_id = data.get("device_id")

    if key not in db:
        return jsonify({"status": "error", "reason": "invalid_key"})

    license_data = db[key]

    # première activation → bind PC
    if license_data["device_id"] is None:
        db[key]["device_id"] = device_id
        return jsonify({"status": "ok", "reason": "activated"})

    # déjà lié
    if license_data["device_id"] == device_id:
        return jsonify({"status": "ok", "reason": "valid_device"})

    return jsonify({"status": "error", "reason": "device_mismatch"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)