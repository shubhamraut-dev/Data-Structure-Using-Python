class TreeNode:
    def __init__(self, data):
        self.data = data
        self.childern = []
        self.parent = None

    def add_child(self, child_tree):
        child_tree.parent = self
        self.childern.append(child_tree)

    def get_level(self, level = 0):
        if self.parent == None:
            return level
        
        if self.parent:
            return self.parent.get_level(level + 1)
        
        return level

    def print_tree(self):
        spaces = ' ' * self.get_level() * 3
        spaces += "|__" if self.parent else ""
        print(spaces + self.data)
        for child in self.childern:
            child.print_tree()


root = TreeNode("Electronics")

laptop = TreeNode("Laptop")
cell_phone = TreeNode("Cell Phone")
tv = TreeNode("TV")

mac = TreeNode("Mac")
surface = TreeNode("Surface")
thinkpad = TreeNode("Thinkpad")

iphone = TreeNode("IPhone")
samsung = TreeNode("Samsung")
google_pixel = TreeNode("Google Pixel")

onida = TreeNode("Onida")
samsung_tv = TreeNode("Samsung")
lg = TreeNode("LG")

laptop.add_child(mac)
laptop.add_child(surface)
laptop.add_child(thinkpad)

cell_phone.add_child(iphone)
cell_phone.add_child(samsung)
cell_phone.add_child(google_pixel)

tv.add_child(onida)
tv.add_child(samsung_tv)
tv.add_child(lg)

root.add_child(laptop)
root.add_child(cell_phone)
root.add_child(tv)


root.print_tree()