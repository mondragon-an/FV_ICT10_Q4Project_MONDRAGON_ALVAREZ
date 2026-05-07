from pyscript import document, display
import logging
logging.getLogger('matplotlib').setLevel(logging.ERROR)
import numpy as np
import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt

days = []
absences = []

def add_data(event=None):
    value_input = document.getElementById("absences").value
    if value_input == "":
        return

    day = document.getElementById("day").value
    value = int(value_input)

    days.append(day)
    absences.append(value)

    document.getElementById("absences").value = ""
    document.getElementById("message").innerHTML = f"Saved: {day} — {value} absence(s)"

    show_graph(None)

def reset_attendance(event=None):
    days.clear()
    absences.clear()
    document.getElementById("message").innerHTML = "Data has been reset."
    document.getElementById("graph").innerHTML = "<p>Enter data to see the graph.</p>"

def show_graph(event=None):
    graph_div = document.getElementById("graph")

    if len(days) == 0:
        document.getElementById("message").innerHTML = "No data submitted yet."
        return

    x = np.arange(len(days))
    y = np.array(absences)

    plt.clf()
    fig, ax = plt.subplots(facecolor="white")

    ax.plot(x, y, marker="o", color="#8B445C", linewidth=2,
            markerfacecolor="#482C3D", markeredgecolor="#8B445C", markersize=7)

    ax.grid(True, color="#A38893", alpha=0.3, linestyle="--")
    ax.set_facecolor("#FDFAF9")

    ax.set_xticks(x)
    ax.set_xticklabels(days, fontsize=10, color="#482C3D")
    ax.tick_params(colors="#482C3D")

    ax.set_title("Weekly Attendance — Absences", fontsize=13, color="#482C3D", pad=14)
    ax.set_xlabel("Day", fontsize=10, color="#735453")
    ax.set_ylabel("Number of Absences", fontsize=10, color="#735453")

    for spine in ax.spines.values():
        spine.set_edgecolor("#A38893")

    graph_div.innerHTML = ""
    display(fig, target="graph")
    plt.close(fig)