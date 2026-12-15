# Student Record Management
# Store student IDs and names; retrieve records using hashing.
# Problem statement
# A training institute needs fast student lookup by ID. Implement a hash table of size 5 with
# insertion, search and collision handling using separate chaining.


class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(size)]
        
    def hash_fun(self, key):
        return key % self.size
    
    def insert(self, key, val):
        idx = self.hash_fun(key)
        for i , (id, name) in enumerate(self.table[idx]):
            if id == key:
                self.table[idx][i] = (key, val)
        self.table[idx].append((key, val))  
        
    def search(self, key):
        idx = self.hash_fun(key)
        for id, name in self.table[idx]:
            if id == key:
                return name
        return None
    
    
    def display(self):
        for i, bucket in enumerate(self.table):
            print(i, ":", bucket)
            
if __name__ == "__main__":
    data = {101: "Rahul", 106: "Priya", 102: "Kiran",
        111: "Anjali", 103: "Arjun"}

    std = HashTable(5)

    for key, val in data.items():
        std.insert(key, val)
    
    std.display()

    print("Search:", std.search(106))
    print("Search:", std.search(999))


# 2
student_dict = {
101: "Rahul", 106: "Priya", 102: "Kiran",
111: "Anjali", 103: "Arjun"
}

print(student_dict.get(106))