#my_tuple = (42, 3.14, "Hello", 100, 2.718, "World", 7, 9.81, "Python", 365)
#print('Original tuple: ', my_tuple)
#print('\n')
#my_tuple = (1, 2, 3, 2, 4, 2, 5, 2, 6, 2, "apple", "banana", "apple", "apple")
#print('Original tuple with duplicates:', my_tuple)
#count_2 = my_tuple.count(2)
#print(f"\nThe number 2 appears {count_2} times in the tuple \n")


#original_tuple = (10, 20, 30, 40, 50)
#print("Original Tuple:")
#print(original_tuple)
#my_list = list(original_tuple)
#print("\nConverted List: ")
#print(my_list)
#my_list.append(60)
#print("\nAfter adding 60:")
#print(my_list)
#my_list.remove(20)
#print("\nAfter removing 20:")
#print(my_list)
#modified_tuple = tuple(my_list)
#print("\nModified Tuple:")
#print(modified_tuple)


#nested_tuple = (
#    (1, 2, 3),
 #   (4, 5, 6),
  #  (7, 8, 9),
   # ("apple", "banana", "cherry"),
 #   (10.5, 20.5, 30.5)
#)
#print("Nested Tuple:",nested_tuple)
#print('nested_tuple[3][1] --> ',nested_tuple[3][1]) 
#print('nested_tuple[0][2]',nested_tuple[0][2]) 

#my_set = {42, 3.14, "Hello", 100, 2.718, "World", "Python"}
#print('Original set with 7 elements :', my_set)

#my_set.add(6)
#my_set.add(7)
#my_set.add(4) 
#print('After adding 6,7 and 4 :', my_set)

#my_set.update([8, 9, 10])
#print('After adding multiple elements 8, 9, 10 :', my_set)

#my_set.remove(3.14)
#print('After removing 3.14 :', my_set)
#my_set.discard("Hello")
#print('After discarding "Hello" :', my_set)

#set1 = {1, 2, 3, 4, 5}
#set2 = {4, 5, 6, 7, 8}
#print("Set 1: ",set1)
#print("\nSet 2: ",set2)
#union_set = set1.union(set2)
#print("\nUnion of Set 1 and Set 2: ",union_set)
#intersection_set = set1.intersection(set2)
#print("\nIntersection of Set 1 and Set 2: ",intersection_set)


#print('jhon\'s marks:', students["jhon"])
#students["Alice"] = 88
#print('After adding Alice:', students)
#students["jhon"] = 90
#
students = {
    "jhon": 50,
    "snow": 92,
    "Charlie": 78,
    'Alice': 85,
    'mueed':100
}
print("Original Dictionary:", students)
students.pop("snow")
print('After removing snow:', students)
students.update({"Charlie": 85})
print('After updating Charlie\'s marks:', students)
del students["Charlie"]
print('After deleting Charlie:', students)
print('lenght of dictionary:', len(students))