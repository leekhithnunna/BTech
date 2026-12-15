import heapq
import tkinter as tk
from tkinter import messagebox
import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def prims_algorithm(graph, start_node):
    mst = []  # Minimum Spanning Tree
    visited = set([start_node])
    edges = [(cost, start_node, to) for to, cost in graph[start_node]]
    heapq.heapify(edges)

    while edges:
        cost, frm, to = heapq.heappop(edges)
        if to not in visited:
            visited.add(to)
            mst.append((frm, to, cost))

            for to_next, cost in graph[to]:
                if to_next not in visited:
                    heapq.heappush(edges, (cost, to, to_next))
    
    return mst

def display_mst(mst):
    G = nx.Graph()
    for frm, to, cost in mst:
        G.add_edge(frm, to, weight=cost)
    
    pos = nx.spring_layout(G)
    edge_labels = {(frm, to): cost for frm, to, cost in mst}

    plt.figure(figsize=(8, 6))
    nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=500, font_size=10)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color='red')
    plt.title("Minimum Spanning Tree")
    plt.show()

def run_prim_and_display():
    start_node = start_node_entry.get().strip().upper()
    if start_node not in graph:
        messagebox.showerror("Error", "Start node not in graph.")
        return
    
    mst = prims_algorithm(graph, start_node)
    display_mst(mst)

graph = {
    'A': [('C', 3)],
    'B': [('C', 10), ('D', 4)],
    'C': [('A', 3), ('B', 10), ('D', 2), ('E', 6)],
    'D': [('B', 4), ('C', 2), ('E', 1)],
    'E': [('D', 1), ('C', 6)]
}

# Set up GUI
root = tk.Tk()
root.title("Prim's Algorithm GUI")

tk.Label(root, text="Start Node:").pack(pady=10)
start_node_entry = tk.Entry(root)
start_node_entry.pack(pady=5)

run_button = tk.Button(root, text="Run Prim's Algorithm", command=run_prim_and_display)
run_button.pack(pady=20)

root.mainloop()
