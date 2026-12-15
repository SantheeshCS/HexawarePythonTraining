# Course Category Management
# Insert, search and traverse course category IDs using a Binary Search Tree.
# Problem statement
# An LMS stores unique course category IDs. Build a BST that supports insertion, searching for a
# specified ID, and displaying the IDs using inorder, preorder and postorder traversal.

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def insert(root, key):
    if not root:
        return Node(key)
    if key < root.data:
        root.left = insert(root.left, key)
    elif key > root.data:
        root.right = insert(root.right, key)
    return root

def inorder(root, res):
    if not root:
        return res
    inorder(root.left, res)
    res.append(root.data)
    inorder(root.right, res)
    return res

def preorder(root, res):
    if not root:
        return res
    res.append(root.data)
    preorder(root.left, res)
    preorder(root.right, res)
    return res

def postorder(root, res):
    if not root:
        return res
    postorder(root.left, res)
    postorder(root.right, res)
    res.append(root.data)
    return res

def search(root, key):
    if not root: return False
    if root.data == key: return True
    if key < root.data:
        return search(root.left, key)
    return search(root.right, key)

root = None 
values = [50, 30, 70, 20, 40, 60, 80]
for v in values:
    root =insert(root, v)
    
print("Inorder Traversal:", inorder(root, []))
print("Preorder Traversal:", preorder(root, []))
print("Postorder Traversal:", postorder(root, []))

target = int(input("Enter the course category ID to search: "))
print("Search Result:", search(root, target))