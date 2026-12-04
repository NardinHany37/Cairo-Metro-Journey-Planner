class Hashtable:
    # using a prime number for the size of the hash table to reduce collisions
    # use it for searching and adding stations to the hash table easly
    #time complexity is O(1) for average case and O(n) for worst case

    def __init__(self):
        self.size = 199
        self.array = [None] * self.size

    def hash_function(self, station_name):
        hash_value = 0
        for char in station_name.lower():
            hash_value = (hash_value * 31 + ord(char)) % self.size
        return hash_value
    
## Quadritc Secondary Probing          
    def add(self, name):
        index = self.hash_function(name)
        for i in range(self.size):
            new_index = (index + i**2) % self.size

            if self.array[new_index] is None:
                self.array[new_index] = name
                return new_index

            if self.array[new_index] == name:
                return new_index
        return -1 
    
## linear Probing after (((adding))) all stations to reduce collisions        
    def display(self):
        for index, name in enumerate(self.array):
            if name is not None:
                print(index,"==", name)

## Quadritc Secondary Probing to reduce collisions and clustering
    def search(self, station_name):
        index = self.hash_function(station_name)
        for i in range(self.size):
            new_index = (index + i**2) % self.size
            if self.array[new_index] is None:
                return None
            if self.array[new_index] == station_name:
                print(new_index, "==", station_name)
                return new_index

        return None