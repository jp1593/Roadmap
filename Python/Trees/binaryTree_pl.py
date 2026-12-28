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

    def searchNode(self, targetNode): 
        if self.lastUsedIndex == 0: 
            return "Binary Tree is empty"
        for i in range(1, self.lastUsedIndex+1): 
            if self.customList[i] == targetNode: 
                return "Target Node is in the Binary Tree"
        return "Target Node is not in the Binary Tree"

    def preorderTraversal(self, index): 
        if index <= 0: 
            return
        if index > self.lastUsedIndex: 
            return 
        print(self.customList[index])
        self.preorderTraversal(2*index)
        self.preorderTraversal((2*index)+1)
        
         

newBT = BinaryTree(8)
newBT.insertNode("Drinks")
newBT.insertNode("Hot")
newBT.insertNode("Cold")
newBT.insertNode("Coffe")
newBT.insertNode("Tea")
newBT.searchNode("Tea")
newBT.preorderTraversal(1)