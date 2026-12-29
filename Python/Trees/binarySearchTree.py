import sys
import os

# This part is required to set the path for the usage of the custom Queue created time before
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import Queue.LinkedList_Queue as queue

class BSTNode: 
    def __init__(self, data):
        self.data = data
        self.leftChild = None
        self.rightChild = None

def insertNode(rootNode, nodeValue):
    if rootNode.data == None: 
        rootNode.data = nodeValue
    elif nodeValue <= rootNode.data: 
        if rootNode.leftChild is None: 
            rootNode.leftChild = BSTNode(nodeValue) 
        else: 
            insertNode(rootNode.leftChild, nodeValue)
    else:  
        if rootNode.rightChild is None: 
            rootNode.rightChild = BSTNode(nodeValue) 
        else: 
            insertNode(rootNode.rightChild, nodeValue)
    return "Node succesfully inserted"

def preOrderTraversal(rootNode): 
    if not rootNode: 
        return 
    print(rootNode.data)
    preOrderTraversal(rootNode.leftChild)
    preOrderTraversal(rootNode.rightChild)

def inOrderTraversal(rootNode): 
    if not rootNode: 
        return 
    inOrderTraversal(rootNode.leftChild)
    print(rootNode.data)
    inOrderTraversal(rootNode.rightChild)


def postOrderTraversal(rootNode): 
    if not rootNode: 
        return 
    postOrderTraversal(rootNode.leftChild)
    postOrderTraversal(rootNode.rightChild)
    print(rootNode.data)

def levelOrderTraversal(rootNode): 
    if not rootNode: 
        return 
    customQueue = queue.Queue()
    customQueue.enqueue(rootNode)
    while not customQueue.isEmpty(): 
        current = customQueue.dequeue()
        print(current.value.data)
        if current.value.leftChild is not None: 
            customQueue.enqueue(current.value.leftChild)
        if current.value.rightChild is not None: 
            customQueue.enqueue(current.value.rightChild)
    
def searchNode(rootNode, targetValue):
    if not rootNode:
        return "Node not found"
    if rootNode.data == targetValue:
        return "Node has been found"
    if targetValue <= rootNode.data:
        return searchNode(rootNode.leftChild, targetValue)
    return searchNode(rootNode.rightChild, targetValue)

def minValue(bstNode): 
    current = bstNode
    while current.leftChild is not None: 
        current = current.leftChild
    return current

def deleteNode(rootNode, nodeValue): 
    if rootNode is None: 
        return rootNode
    if nodeValue < rootNode.data: 
        rootNode.leftChild = deleteNode(rootNode.leftChild, nodeValue)
    elif nodeValue > rootNode.data: 
        rootNode.rightChild = deleteNode(rootNode.rightChild, nodeValue)
    else: 
        if rootNode.leftChild is None: 
            temp = rootNode.rightChild 
            rootNode = None 
            return temp
        
        if rootNode.rightChild is None: 
            temp = rootNode.leftChild 
            rootNode = None 
            return temp

        temp = minValue(rootNode.rightChild)
        rootNode.data = temp.data 
        rootNode.rightChild = deleteNode(rootNode.righChild, temp.data)
    return rootNode

def deleteBST(rootNode): 
    rootNode.data = None
    rootNode.leftChild = None 
    rootNode.rightChild = None
    return "BST has been deleted"


newBST = BSTNode(None)
insertNode(newBST, 70)
insertNode(newBST, 50)
insertNode(newBST, 90)
insertNode(newBST, 30)
insertNode(newBST, 60)
insertNode(newBST, 80)
insertNode(newBST, 100)
insertNode(newBST, 20)
insertNode(newBST, 40)
print("\nPreOrder Traversal:")
preOrderTraversal(newBST)
print("\nInOrder Traversal:")
inOrderTraversal(newBST)
print("\npostOrder Traversal:")
postOrderTraversal(newBST)
print("\nLevelOrder Traversal:")
levelOrderTraversal(newBST)

print(f"\nSearch Node Output:", searchNode(newBST, 20))

deleteNode(newBST, 100) 
print("\nAfter delete:")
levelOrderTraversal(newBST)

deleteBST(newBST)
print("\nAfter full delete:")
levelOrderTraversal(newBST)