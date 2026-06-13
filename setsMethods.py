set1 = {"Alice", "Bob", "Charlie"}
print(set1)

set1.remove("Bob")
print(set1)

set1.add("David")
print(set1)

set1.discard("Charlie")
print(set1)

set1.clear()
print(set1)

print(len(set1))
print("Alice" in set1)
print("David" not in set1)
