#  This is a list of numbers showcasing the use of different list operations.
#creating an empty list
my_list=[]

#addding elements to my my_list, append can only add one item at a time. 
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print("appended list: ",  my_list)

#inserting the value 15 on the second position
my_list.insert(2, 15)
print("insert list: ", my_list)

#extending the list with more values
another_list=[50, 60, 70]
my_list.extend(another_list)
print("extended list: ", my_list)

#removing the last iteam 70 from the list
my_list.pop()
print("pop list: ", my_list)

#sorting my list in asceding order
my_list.sort()
print("asceding list: ", my_list)
#just curious i will do descending order
#my_list.sort(reverse=True)
#print("descending list: ", my_list)

#find and print the index of the value 30
if 30 in my_list:
    print("found", 30)
    print("index", my_list.index(30))




