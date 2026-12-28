import sys
import os

# This part is required to set the path for the usage of the custom Queue created time before
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import Queue.LinkedList_Queue as queue

class TreeNode: 
    def __init__(self, data):
        self.rightChild = None 
        self.leftChild = None
        self.data = data

newBT = TreeNode("Drinks")
hot = TreeNode("Hot")
cold = TreeNode("Cold")
tea = TreeNode("Tea")
coffee = TreeNode("Coffee")
hot.leftChild = tea 
hot.rightChild = coffee
newBT.leftChild = hot 
newBT.rightChild = cold

def preOrderTraversal(rootNode): 
    if not rootNode: 
        return 
    print(rootNode.data)
    preOrderTraversal(rootNode.leftChild)
    preOrderTraversal(rootNode.rightChild)

print("--- Pre-Order ---")
preOrderTraversal(newBT)
print()

def inOrderTraversal(rootNode): 
    if not rootNode: 
        return 
    inOrderTraversal(rootNode.leftChild)
    print(rootNode.data)
    inOrderTraversal(rootNode.rightChild)

print("--- In-Order ---")
inOrderTraversal(newBT)
print()

def postOrderTraversal(rootNode): 
    if not rootNode: 
        return
    postOrderTraversal(rootNode.leftChild)
    postOrderTraversal(rootNode.rightChild)
    print(rootNode.data)

print("--- Post-Order ---")
postOrderTraversal(newBT)
print()


def levelOrderTraversal(rootNode):  
    if not rootNode: 
        return 
    else: 
        customQueue = queue.Queue()
        customQueue.enqueue(rootNode)
        while not customQueue.isEmpty(): 
            root = customQueue.dequeue()
            print(root.value.data)
            if root.value.leftChild is not None: 
                customQueue.enqueue(root.value.leftChild)
            if root.value.rightChild is not None: 
                customQueue.enqueue(root.value.rightChild)

 
print("--- Level-Order ---")
levelOrderTraversal(newBT)
print()

def searchNode(rootNode, nodeValue):
    if not rootNode: 
        return "Binary Tree doesn't exists" 
    else: 
        customQueue = queue.Queue()
        customQueue.enqueue(rootNode)
        while not customQueue.isEmpty(): 
            root = customQueue.dequeue()
            if nodeValue == root.value.data: 
                return "The value is on the tree"
            if root.value.leftChild:
                customQueue.enqueue(root.value.leftChild)
            if root.value.rightChild: 
                customQueue.enqueue(root.value.rightChild)
        return "Value not found in tree"
    
def insertNodeBT(rootNode, newNode): 
    if not rootNode: 
        return newNode 
    else: 
        customQueue = queue.Queue()
        customQueue.enqueue(rootNode)
        while not customQueue.isEmpty(): 
            root = customQueue.dequeue()
            if root.value.leftChild is not None:
                customQueue.enqueue(root.value.leftChild)
            else: 
                root.value.leftChild = newNode
                return "Succesfully inserted"
            if root.value.rightChild is not None:
                customQueue.enqueue(root.value.rightChild)
            else: 
                root.value.rightChild = newNode
                return "Succesfully inserted"

def getDeepestNode(rootNode): 
    if not rootNode: 
        return None
    customQueue = queue.Queue()
    customQueue.enqueue(rootNode)
    deepestNode = None
    while not customQueue.isEmpty(): 
        current = customQueue.dequeue()
        deepestNode = current
        if current.value.leftChild is not None: 
            customQueue.enqueue(current.value.leftChild)
        if current.value.rightChild is not None: 
            customQueue.enqueue(current.value.rightChild)
    return deepestNode.value

def deleteDeepestNode(rootNode, dNode): 
    if not rootNode: 
        return 
    else: 
        customQueue = queue.Queue()
        customQueue.enqueue(rootNode)
        while not customQueue.isEmpty(): 
            current = customQueue.dequeue()
            if current.value is dNode: 
                current.value = None
                return 
            if current.value.rightChild: 
                if current.value.rightChild is dNode: 
                    current.value.rightChild = None
                    return
                else: 
                    customQueue.enqueue(current.value.rightChild)
            if current.value.leftChild: 
                if current.value.leftChild is dNode: 
                    current.value.leftChild = None
                    return
                else: 
                    customQueue.enqueue(current.value.leftChild)



def deleteNodeBT(rootNode, targetNode): 
    if not rootNode: 
        return "Binary Tree don't exist"
    else: 
        customQueue = queue.Queue()
        customQueue.enqueue(rootNode)
        while not customQueue.isEmpty(): 
            current = customQueue.dequeue()
            if current.value.data == targetNode: 
                deepestNode = getDeepestNode(rootNode)
                current.value.data = deepestNode.data
                deleteDeepestNode(rootNode, deepestNode)
                return "Node has successfuly being deleted"
            if current.value.leftChild is not None: 
                customQueue.enqueue(current.value.leftChild)
            if current.value.rightChild is not None: 
                customQueue.enqueue(current.value.rightChild)
        return "Failed to delete"
    
def deleteBT(rootNode): 
    if rootNode is None: 
        return "Binary Tree don't exist"
    else: 
        rootNode.data = None
        rootNode.leftChild = None
        rootNode.rightChild = None
        return "BT has been deleted"

print("--- Search-Node ---")
print(searchNode(newBT, "Hot"))
print()

# Node addition to btree
newNode = TreeNode("Coca-Cola")
print(insertNodeBT(newBT, newNode))
levelOrderTraversal(newBT)

# Find deepest Node
deepstNode = getDeepestNode(newBT)
print("DEEPEST:", deepstNode.data)

# Erase deepest Node
# newNode = getDeepestNode(newBT)
# deleteDeepestNode(newBT, newNode)
# levelOrderTraversal(newBT)

# Erase Node in BTree
deleteNodeBT(newBT, "Tea")
levelOrderTraversal(newBT)

# Erase hole Binary Tree
deleteBT(newBT)
levelOrderTraversal(newBT)