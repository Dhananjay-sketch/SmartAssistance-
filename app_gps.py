from flask import Flask, request, jsonify, send_from_directory
from gps_nav import navigator, coords, a_star_geo, nearest_node, speak
import threading
import os

print("Loading campus map from:", os.path.abspath("campus.json"))

app = Flask(__name__, static_folder="static")

@app.route("/")
def home():
    return send_from_directory("static", "gps_client.html")

@app.post("/update_location")
def update_location():
    data = request.get_json()
    lat, lon = data["lat"], data["lon"]

    nearest, dist = nearest_node(lat, lon, coords)
    navigator["current"] = nearest

    if dist < 15:  # within 15 meters of a node
        print(f"🔹 Snapped to {nearest} ({dist:.1f}m)")
    else:
        print(f"📍 Raw location ({lat:.5f},{lon:.5f}) — nearest: {nearest} ({dist:.1f}m)")

    return jsonify({"status": "ok", "nearest": nearest, "distance": round(dist, 2)})


@app.post("/set_destination")
def set_destination():
    data = request.get_json()
    place = data.get("node")

    if place not in coords:
        return jsonify({"error": "unknown location"}), 400
    
    navigator.set_target(place)
    return jsonify({"status": f"destination set to {place}"})


@app.get("/route")
def get_route():
    if not navigator.current_ll or not navigator.target:
        return jsonify({"route": []})

    near, _ = nearest_node(*navigator.current_ll)
    route = a_star_geo(near, navigator.target) or []

    return jsonify({"route": route})


if __name__ == "__main__":
    # Start background navigation loop
    t = threading.Thread(target=navigator.loop, daemon=True)
    t.start()

    print("✅ GPS Navigation Server Running at: http://127.0.0.1:5000")
    speak("GPS navigation server started")
    app.run(host="0.0.0.0", port=5000, debug=False)
