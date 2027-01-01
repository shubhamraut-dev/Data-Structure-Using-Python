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


    def pre_order_traversal(self, pre_order_tree_list = None):

        if pre_order_tree_list is None:
            pre_order_tree_list = []

        pre_order_tree_list.append(self.data)

        if self.left:
            self.left.pre_order_traversal(pre_order_tree_list)

        if self.right:
            self.right.pre_order_traversal(pre_order_tree_list)

        return pre_order_tree_list

    # def pre_order_traversal(self):
    #     elements = []
    #     elements.append(self.data)
    #     if self.left:
    #         elements += self.left.pre_order_traversal()

    #     if self.right:
    #         elements += self.right.pre_order_traversal()

    #     return elements


    def in_order_traversal(self, in_order_tree_list = None):
        if in_order_tree_list is None:
            in_order_tree_list = []

        if self.left:
            self.left.in_order_traversal(in_order_tree_list)

        in_order_tree_list.append(self.data)
        
        if self.right:
            self.right.in_order_traversal(in_order_tree_list)

        return in_order_tree_list

    def post_order_traversal(self, post_order_tree_list = None):

        if post_order_tree_list is None:
            post_order_tree_list = []

        if self.left:
            self.left.post_order_traversal(post_order_tree_list)

        if self.right:
            self.right.post_order_traversal(post_order_tree_list)

        post_order_tree_list.append(self.data)
        return post_order_tree_list


binary_tree = BinaryTree(15)
binary_tree.add_child(12)
binary_tree.add_child(7)
binary_tree.add_child(14)
binary_tree.add_child(27)
binary_tree.add_child(20)
binary_tree.add_child(88)
binary_tree.add_child(23)

print(binary_tree.pre_order_traversal())
print(binary_tree.in_order_traversal())
print(binary_tree.post_order_traversal())

