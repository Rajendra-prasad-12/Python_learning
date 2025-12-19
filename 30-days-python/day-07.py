#Day 07 SET 

# sets
'''Set is a collection of items. Let me take you back to your elementary or high school Mathematics lesson. 
The Mathematics definition of a set can be applied also in Python. 
Set is a collection of unordered and un-indexed distinct elements. 
In Python set is used to store unique items, 
and it is possible to find the union, intersection, difference, symmetric difference, subset, super set and disjoint set among sets.'''
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}


'''
print(len(it_companies))
print(it_companies.add("Twitter"))
print(it_companies)
'''
it_companies.update(["TCS", "Accenture", "Cognizant", "tech Mahindra"])
print(it_companies)

it_companies.remove("TCS")
print(it_companies)


'''diff bet discard and remove 
if value not present in set.remove()
it will throw key error
whereas in discard it is not like that '''
#it_companies.remove("Flex")
it_companies.discard("Flex")

A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}

C=A.union(B)
print(C)

D=A.intersection(B)
print(D)

print(A.issubset(B))
print(B.issubset(A))

F = A.union(B)
print(F)

G = B.union(A)
print(G)

print(A.symmetric_difference(B))



age = [22, 19, 24, 25, 26, 24, 25, 24]

ages =set(age)

print(len(age))
print(len(ages))

split_ = "I am a teacher and I love to inspire and teach people.".split()
print(split_)

new_set = set(split_)
print(len(new_set))
print(new_set)