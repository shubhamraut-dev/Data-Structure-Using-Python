class HashTable:
    def __init__(self):
        self.MAX = 100
        self.arr = [None for _ in range(100)]

    def get_hash(self, key):
        h = 0
        for char in key:
            h += ord(char)

        return h % self.MAX

    def add(self, key, value):
        pass

find_hash = HashTable()
print(find_hash.get_hash('March 6'))

# 77 + 97+ 114 + 99 + 104 + 32 + 54 (ASCII Value)