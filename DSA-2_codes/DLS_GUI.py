import tkinter as tk
import time

class Node:
    def __init__(self, value):
        self.value = value
        self.children = []

def add_child(parent, child):
    parent.children.append(child)

# Create the nodes of the tree
root = Node('1')
node_2 = Node('2')
node_3 = Node('3')
node_4 = Node('4')
node_5 = Node('5')
node_6 = Node('6')

# Build the tree by adding children to the nodes
add_child(root, node_2)
add_child(root, node_3)
add_child(node_2, node_4)
add_child(node_2, node_5)
add_child(node_3, node_6)

# Set up GUI
class TreeVisualizer(tk.Tk):
    def __init__(self, root_node):
        super().__init__()
        self.title("Depth-Limited Search Visualization")
        self.canvas = tk.Canvas(self, width=400, height=400, bg="white")
        self.canvas.pack()
        self.node_positions = {}
        self.root_node = root_node
        self.draw_tree(root_node, 200, 50, 100)

    def draw_tree(self, node, x, y, x_offset):
        self.node_positions[node.value] = (x, y)
        self.canvas.create_oval(x-15, y-15, x+15, y+15, fill="lightblue")
        self.canvas.create_text(x, y, text=node.value, font=("Arial", 12))
        for child in node.children:
            child_x = x - x_offset + (x_offset * 2 * (node.children.index(child) / (len(node.children)-1))) if len(node.children) > 1 else x
            child_y = y + 70
            self.canvas.create_line(x, y+15, child_x, child_y-15)
            self.draw_tree(child, child_x, child_y, x_offset/2)

    def animate_search(self, node, target, depth_limit):
        if depth_limit == 0:
            return None
        self.highlight_node(node.value, "yellow")
        self.update()
        time.sleep(1)
        if node.value == target:
            self.highlight_node(node.value, "green")
            return node
        if depth_limit > 0:
            for child in node.children:
                result = self.animate_search(child, target, depth_limit - 1)
                if result is not None:
                    return result
        self.highlight_node(node.value, "red")
        return None

    def highlight_node(self, node_value, color):
        x, y = self.node_positions[node_value]
        self.canvas.create_oval(x-15, y-15, x+15, y+15, fill=color)
        self.canvas.create_text(x, y, text=node_value, font=("Arial", 12))

def run_visualization():
    app = TreeVisualizer(root)
    app.after(1000, lambda: app.animate_search(root, '5', 2))
    app.mainloop()

# Start the visualization
run_visualization()
