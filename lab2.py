

list = [4,5,6]
list.append(2)
list.append(3)
print(list)
print(type(list))

tup = tuple(list)
print(tup)
print(type(tup))


set1= {1,2,3,4,5}
set2 = {6,7,8,4,8,9}

union_set = set1.union(set2)
intersection_set = set1.intersection(set2)
print('union set = ',union_set)
print('intersection set = ',intersection_set)


student = {
    'id' : '4234',
    'name' : 'mueeed',
    'department' : 'SE'
}
print('ID = ',student['id'])
print(student)