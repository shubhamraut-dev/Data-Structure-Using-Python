
class HashTable:
    def __init__(self):
        self.MAX = 100
        self.arr = [None for _ in range(100)]

    def get_hash(self, key):  ## Finding hash value
        h = 0
        for char in key:
            h += ord(char)

        return h % self.MAX

    def __setitem__(self, key, value):
        h = self.get_hash(key)
        self.arr[h] = value

    def __getitem__(self, key):
        h = self.get_hash(key)
        return self.arr[h]

    def __delitem__(self, key):
        h = self.get_hash(key)
        self.arr[h] = None
    

find_hash = HashTable()

print(find_hash.get_hash('march 6'))


my_hash = HashTable()
my_hash['march 6'] = 100

print(my_hash['march 6'])

print(my_hash.arr)
del(my_hash['march 6'])
print(my_hash.arr)



