import math, json, threading, time
import pyttsx3

# Text-to-speech
import threading
from math import radians, cos, sin, asin, sqrt

def haversine(lat1, lon1, lat2, lon2):
    """Calculate distance in meters between two lat/lon points."""
    R = 6371000  # Earth radius in meters
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat / 2) ** 2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon / 2) ** 2
    c = 2 * asin(sqrt(a))
    return R * c


def nearest_node(lat, lon, coords):
    """Return the nearest campus node name and distance (m)."""
    min_node, min_dist = None, float('inf')
    for node, (nlat, nlon) in coords.items():
        d = haversine(lat, lon, nlat, nlon)
        if d < min_dist:
            min_node, min_dist = node, d
    return min_node, min_dist

engine = pyttsx3.init()

def speak(msg):
    print("🔊:", msg)
    threading.Thread(target=lambda: _speak(msg), daemon=True).start()

def _speak(msg):
    engine.say(msg)
    try:
        engine.runAndWait()
    except RuntimeError:
        pass  # ignore "run loop already started"


# Load map
def load_map(path="campus.json"):
    with open(path) as f: 
        return json.load(f)

campus = load_map()
coords = campus["coords"]
paths  = campus["paths"]
dist   = campus["distances"]

# Haversine distance (meters) between GPS points
def haversine(a, b):
    R = 6371000.0
    lat1, lon1 = map(math.radians, a)
    lat2, lon2 = map(math.radians, b)
    dlat = lat2 - lat1
    dlon = lon2 - lon1

    h = math.sin(dlat/2)**2 + math.cos(lat1)*math.cos(lat2)*math.sin(dlon/2)**2
    return 2 * R * math.asin(math.sqrt(h))

# Find nearest campus node from GPS location
def nearest_node(lat, lon):
    best = None
    best_d = float("inf")
    
    for node, c in coords.items():
        d = haversine((lat, lon), tuple(c))
        if d < best_d:
            best = node
            best_d = d

    return best, best_d

# A* Search using GPS heuristic
import heapq

def a_star_geo(start, goal):
    def h(n): return haversine(tuple(coords[n]), tuple(coords[goal]))

    q = [(0, [start])]
    seen = set()

    while q:
        cost, path = heapq.heappop(q)
        n = path[-1]

        if n == goal:
            return path

        if n in seen: 
            continue
        seen.add(n)

        for nb in paths.get(n, []):
            edge = f"{n}-{nb}"
            g = dist.get(edge, haversine(tuple(coords[n]), tuple(coords[nb])))
            heapq.heappush(q, (cost + g + h(nb), path + [nb]))

    return None

# Navigation controller
class Navigator:
    def __init__(self):
        self.target = None
        self.route = []
        self.idx = 0
        self.current_ll = None
        self.running = False
        self.lock = threading.Lock()

    def set_target(self, place):
        with self.lock:
            self.target = place
            self.route = []
            self.idx = 0
            speak(f"Destination set to {place}")

    def update_location(self, lat, lon):
        with self.lock:
            self.current_ll = (lat, lon)

    def compute(self):
        with self.lock:
            if not self.target or not self.current_ll:
                return

            # Find nearest campus node
            near, dist_m = nearest_node(*self.current_ll)

            # (Re)compute route if needed
            if not self.route or near not in self.route[self.idx:]:
                self.route = a_star_geo(near, self.target) or []
                self.idx = 0
                if self.route:
                    speak(f"New route: {' → '.join(self.route)}")
            
            # Guide user to next node
            if self.route:
                if self.idx < len(self.route)-1:
                    next_node = self.route[self.idx+1]
                    next_ll = coords[next_node]
                    # If very close (within 18 meters), move to next waypoint
                    if haversine(self.current_ll, next_ll) < 18:
                        self.idx += 1
                        speak(f"Reached {self.route[self.idx]}")
                    else:
                        speak(f"Go towards {next_node}")

    def loop(self):
        self.running = True
        speak("GPS navigation engine running")
        while self.running:
            self.compute()
            time.sleep(3)  # Check every 3 seconds
edges = {
  "MainGate": {"Parking": 1},
  "Parking": {"Playground": 2, "MainGate": 1},
  "Playground": {"GirlsHostel": 2, "Canteen": 2, "Parking": 2},
  "GirlsHostel": {"HigherEducationBlock": 2, "Playground": 2},
  "Canteen": {"MechanicalBlock": 2, "Playground": 2, "StaffParking": 1},
  "StaffParking": {"Canteen": 1, "AdminBlock": 1},
  "MechanicalBlock": {"CivilBlock": 2, "Canteen": 2},
  "CivilBlock": {"MechanicalBlock": 2, "Library": 1, "BoysHostel": 2},
  "AdminBlock": {"StaffParking": 1, "CSEBlock": 2},
  "CSEBlock": {"AdminBlock": 2, "ECEBlock": 1},
  "ECEBlock": {"CSEBlock": 1, "Library": 1},
  "Library": {"ECEBlock": 1, "CivilBlock": 1},
  "BoysHostel": {"CivilBlock": 2, "PharmacyBlock": 1},
  "PharmacyBlock": {"BoysHostel": 1, "HigherEducationBlock": 2},
  "HigherEducationBlock": {"PharmacyBlock": 2, "GirlsHostel": 2}
}

navigator = Navigator()
