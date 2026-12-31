#sub = {'sub1':65, 'sub2':75, 'sub3':88, 'sub4':85, 'sub5':95}
#print(max(sub))
marks = [65,88,47,98,64]
marks[2] = 89
print(marks)
print(max(marks))
print(min(marks))
avg= sum(marks)/len(marks)
print(avg)
#append
print("before adding new no", marks)
marks.append(0)
print("after aadding new no", marks)

#insert
marks.insert(3, 100)
#marks.insert(100,3)
print("after inserting new no",marks)

#extend
print("before extending new part", marks)
marks.extend([50,40,60])
print("after extend new part", marks)

#traversal== individuall element print krna ho tb
for i in range (len(marks)):
    print(marks[i])


detail = ['achal', True, 56,54.2] #allowed
print(detail[:2]) #starting se                 | both are slicing
print(detail[1:])  #1st index value se end tk  |
#[index:step]    [index:stop_index:step]
