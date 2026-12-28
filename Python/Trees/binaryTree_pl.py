# Binary Tree operations by using Python List

class BinaryTree: 
    def __init__(self, size):
        self.customList = size * [None]
        self.lastUsedIndex = 0 
        self.maxSize = size 

def insertNode(self, value): 
    if self.lastUsedIndex + 1 >= self.maxSize: 
        return "Binary Tree is full" 
    self.customList[self.lastUsedIndex+1] = value
    self.lastUsedIndex += 1
    return "Node has been added"

newBT = BinaryTree(8)
newBT.insertNode("Drinks")
newBT.insertNode("Hot")
newBT.insertNode("Cold")
newBT.insertNode("Coffe")
newBT.insertNode("Tea")