import sys
import os

# This part is required to set the path for the usage of the custom Queue created time before
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import Queue.LinkedList_Queue as queue

class AVLNode: 
    def __init__(self, data):
        self.data = data
        self.leftChild = None 
        self.rightChild = None
        self.height = 1 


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

def searchNode(rootNode, targetValue): 
    if rootNode.data == targetValue: 
        print("Value has been found")
    elif targetValue < rootNode.data: 
        if rootNode.leftChild.data == targetValue: 
            print("Value has been found")
        else: 
            searchNode(rootNode.leftChild, targetValue)
    else: 
        if rootNode.rightChild.data == targetValue: 
            print("Value has been found")
        else: 
            searchNode(rootNode.rightChild, targetValue)


newAVL = AVLNode(10)