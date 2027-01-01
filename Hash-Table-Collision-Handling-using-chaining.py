## Collision Handling - Chaining

class HashTable:
    def __init__(self):
        self.MAX = 10
        self.arr = [[] for _ in range(self.MAX)]

    [[('key','value')], [('key','value'),('key','value')], ('key','value')]

    def get_hash(self, key):  ## Finding hash value
        h = 0
        for char in key:
            h += ord(char)

        return h % self.MAX

    def __setitem__(self, key, value):
        h = self.get_hash(key)
        for idx, key_value in enumerate(self.arr[h]):
            if len(key_value) == 2 and key_value[0] == key:
                self.arr[h][idx] = (key, value)
        else:
            self.arr[h].append((key, value))

    def __getitem__(self, key):
        h = self.get_hash(key)
        for item_key, item_value in self.arr[h]:
            if key == item_key:
                return item_value

        else:
            raise KeyError("Key not found")

    def __delitem__(self, key):
        h = self.get_hash(key)
        
        for idx, key_value in enumerate(self.arr[h]):
            if key == key_value[0]:
                del(self.arr[h][idx])
                return

        else:
            raise KeyError("Key not found")

find_hash = HashTable()

print(find_hash.get_hash('march 6'))
print(find_hash.get_hash('march 17'))


my_hash = HashTable()
my_hash['march 6'] = 100
my_hash['march 17'] = 50
my_hash['march 5'] = 10

print(my_hash['march 6'])
# print(my_hash['march 1'])


print(my_hash['march 17'])
del(my_hash['march 17'])



# print(my_hash.arr)
# del(my_hash['march 6'])
print(my_hash.arr)





