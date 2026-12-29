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

    def preOrderTraversal(self, index): 
        if index <= 0: 
            return
        if index > self.lastUsedIndex: 
            return 
        print(self.customList[index])
        self.preOrderTraversal(2*index)
        self.preOrderTraversal((2*index)+1)

    def inOrderTraversal(self, index): 
        if index <= 0: 
            return
        if index > self.lastUsedIndex: 
            return 
        self.inOrderTraversal(2*index)
        print(self.customList[index])
        self.inOrderTraversal((2*index)+1)

    def postOrderTraversal(self, index): 
        if index <= 0: 
            return
        if index > self.lastUsedIndex: 
            return 
        self.postOrderTraversal(2*index)
        self.postOrderTraversal((2*index)+1)
        print(self.customList[index])

    def levelOrderTraversal(self): 
        if self.lastUsedIndex == 0: 
            return "Binary Tree is empty" 
        for i in range(1, self.lastUsedIndex+1): 
            print(self.customList[i]) 

    def deleteNode(self, targetValue): 
        if self.lastUsedIndex == 0: 
            return "Binary Tree is empty"
        for i in range(1, self.lastUsedIndex+1): 
            if self.customList[i] == targetValue: 
                self.customList[i] = self.customList[self.lastUsedIndex]
                self.customList[self.lastUsedIndex] = None
                self.lastUsedIndex -= 1
                return "Node has been successfully deleted"
        return "Node not found"

    def deleteBT(self): 
        self.customList = None
        self.lastUsedIndex = 0
        return "BT has been deleted"

newBT = BinaryTree(8)
newBT.insertNode("Drinks")
newBT.insertNode("Hot")
newBT.insertNode("Cold")
newBT.insertNode("Coffe")
newBT.insertNode("Tea")
newBT.searchNode("Tea")
print("Preorder Traversal:")
newBT.preOrderTraversal(1)
print("\nInOrder Traversal:")
newBT.inOrderTraversal(1)
print("\npostOrder Traversal:")
newBT.postOrderTraversal(1)
print("\nlevelOrder Traversal:")
newBT.levelOrderTraversal()

#Node deletion
newBT.deleteNode("Tea")
print("\nAfter deletion:")
newBT.levelOrderTraversal()

# Binary Tree deletion
print(newBT.deleteBT())
print(newBT.levelOrderTraversal())

