import tkinter as tk
from tkinter import messagebox

from voice_nav import record_voice, speech_to_text, extract_locations
from search import bfs, dfs, a_star
import json

# Load campus map
with open("campus.json") as f:
    campus = json.load(f)

def voice_navigation():
    result.set("🎤 Listening...")
    record_voice()
    text = speech_to_text()

    if not text:
        result.set("❌ No speech detected, try again")
        return

    start, goal = extract_locations(text, campus["locations"])

    if not start or not goal:
        result.set("❌ Could not detect campus locations. Speak like:\n'from E C E block to canteen'")
        return

    algo = algo_choice.get()
    if algo == "BFS":
        path = bfs(start, goal)
    elif algo == "DFS":
        path = dfs(start, goal)
    else:
        path = a_star(start, goal)

    if path:
        result.set(f"✅ Route: {' → '.join(path)}")
    else:
        result.set("❌ No route found")

# ----------- UI ----------- #
root = tk.Tk()
root.title("🎓 EPCET Smart Campus Voice Navigator")
root.geometry("600x350")

tk.Label(root, text="Choose Path Algorithm:", font=("Arial", 12)).pack(pady=5)

algo_choice = tk.StringVar(value="A*")
tk.OptionMenu(root, algo_choice, "BFS", "DFS", "A*").pack()

tk.Button(
    root,
    text="🎤 Speak Route",
    font=("Arial", 18),
    bg="#4CAF50",
    fg="white",
    command=voice_navigation
).pack(pady=25)

result = tk.StringVar()
tk.Label(root, textvariable=result, font=("Arial", 14), wraplength=500).pack(pady=10)

tk.Label(root, text="Example: 'Navigate from E C E block to Canteen'", font=("Arial", 10), fg="gray").pack()

root.mainloop()
