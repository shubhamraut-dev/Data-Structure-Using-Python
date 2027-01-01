class BinaryTree:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def add_child(self, data):
        if data == self.data:
            return

        if data < self.data:    
            if self.left:
                self.left.add_child(data)
            else:
                self.left = BinaryTree(data)

        else:
            if self.right:
                self.right.add_child(data)
            else:
                self.right = BinaryTree(data)

    def search(self, value):
        if value == self.data:
            return True

        elif value < self.data:
            if self.left:
               return self.left.search(value)

        elif value > self.data:
            if self.right:
               return self.right.search(value)

        return False

    def find_min(self):
        if self.left:
            return self.left.find_min()
        
        return self.data


    def find_max(self):
        if self.right:
            return self.right.find_max()
        
        return self.data

    def calculate_sum(self):
        total = self.data
        if self.left:
            total += self.left.calculate_sum()

        if self.right:
            total += self.right.calculate_sum()

        return total
    

binary_tree = BinaryTree(15)
binary_tree.add_child(12)
binary_tree.add_child(7)
binary_tree.add_child(14)
binary_tree.add_child(27)
binary_tree.add_child(20)
binary_tree.add_child(88)
binary_tree.add_child(23)


print(binary_tree.search(1000))

print(binary_tree.find_min())
print(binary_tree.find_max())
print(binary_tree.calculate_sum())

