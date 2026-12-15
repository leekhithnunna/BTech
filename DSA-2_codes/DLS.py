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

def depth_limited_search(node, target, depth_limit):
    if depth_limit == 0:
        return None
    if node.value == target:
        return node
    if depth_limit > 0:
        for child in node.children:
            result = depth_limited_search(child, target, depth_limit - 1)
            if result is not None:
                return result
    return None

# Perform Depth-Limited Search with a specified depth limit
target_node = depth_limited_search(root, '5', 2)
if target_node:
    print("Target node '" + target_node.value + "' found within the depth limit.")
else:
    print("Target node not found within the depth limit.")
