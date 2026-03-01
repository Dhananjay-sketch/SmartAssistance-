import json
import tkinter as tk
from tkinter import messagebox
from voice_utils import listen_voice, speak
from search import bfs, dfs, a_star

# Load map
with open("campus.json") as f:
    campus = json.load(f)

locations = campus["locations"]

def parse_speech(text):
    start = goal = None
    for loc in locations:
        if loc.lower() in text:
            if start is None:
                start = loc
            else:
                goal = loc
    return start, goal

def voice_route():
    speech = listen_voice()
    start, goal = parse_speech(speech)

    if not start or not goal:
        messagebox.showwarning("Error", "Could not detect valid locations.")
        speak("Try again with clear location names")
        return
    
    search_route(start, goal)

def search_route(start, goal):
    algo = algo_var.get()

    if algo == "BFS":
        path = bfs(start, goal)
    elif algo == "DFS":
        path = dfs(start, goal)
    else:
        path = a_star(start, goal)

    if path:
        result = " ➜ ".join(path)
        result_label.config(text=f"Route: {result}")
        speak("Route found: " + " then ".join(path))
    else:
        result_label.config(text="No route found ❌")
        speak("No route found")

def manual_route():
    start = start_var.get()
    goal = end_var.get()

    if not start or not goal:
        messagebox.showwarning("Error", "Select locations first")
        return
    
    search_route(start, goal)


# UI Window
root = tk.Tk()
root.title("Smart Campus Navigator - Voice UI")
root.geometry("500x400")

tk.Label(root, text="Smart Campus Navigator", font=("Arial", 18)).pack(pady=10)

# dropdowns
start_var = tk.StringVar()
end_var = tk.StringVar()

tk.Label(root, text="Start Location").pack()
tk.OptionMenu(root, start_var, *locations).pack()

tk.Label(root, text="Destination").pack()
tk.OptionMenu(root, end_var, *locations).pack()

algo_var = tk.StringVar(value="BFS")
tk.Label(root, text="Search Method").pack()
tk.OptionMenu(root, algo_var, "BFS", "DFS", "A*").pack()

tk.Button(root, text="Find Route", command=manual_route, bg="lightgreen").pack(pady=10)
tk.Button(root, text="🎤 Speak Route", command=voice_route, bg="lightblue", font=("Arial", 12)).pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12), fg="blue")
result_label.pack(pady=20)

root.mainloop()
