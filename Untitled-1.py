#  how to unpack the dictionary using while loop


student = {
    'name': 'Jahnavi',
    'age': 21,
    'major': 'Computer Science'
}
keys = list(student.keys())
i = 0
while i < len(keys):
    key = keys[i]
    value = student[key]
    print(key, ":", value)
    i += 1
