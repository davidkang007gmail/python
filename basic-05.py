#宣告
print("...........1...........")
list_data=["abcd",786,2.23,"John",70.2,786,786]
print(list_data)
list_data.append('6')
print(list_data)
print(list_data[0])
print(list_data[2:])
tinylist=[123,'John']
print(tinylist*3)

print("...........2..........")
#update
list_data[0]="ABCD"
print(list_data)
#delete
del list_data[1]
print(list_data)
#append
list_data.append('ddddd')
print(list_data)
#insert
list_data.insert(2,'inserted')
print(list_data)

print("...........3.........")
#走訪每個元素by index
for i in list_data:
    print(f"current element= {i}")
    

print("...........4........")
#走訪每個元素by index
print(f"count for 786= {list_data.count(786)}")