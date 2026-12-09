# String
print(".......1........")
for letter in 'python':
    print(f"Current letter:{letter}")
    
# list
print("......2......")
fruits=['banana','apple','mango']
for f in fruits:
    print(f"current fruit:{f}")
        
# dict
print(".....3......")
dict_data = {'banan':20,'apple':50,'mango':30}
for name,key in dict_data.items():
    print(f"{name}數量為{dict_data[name]}")
    
################################################
#dict to list
print("........4...........")
list_data= []
for name,num in dict_data.items():
    list_data.append(name)
    list_data.append(num)
    print(list_data)
    print("####")
print(list_data)

# list內有多個dict
print(".....5......")
items =[{'name':'bill','score':60},
        {'name':'mary','score':70},
    ]
print(items)
print("####")
for item in items:
    print(f"name={item['name']} , score={item['score']}")
    
#使用for in，當list內為dict，item為call by reference不是call by value
print(".........7.........")
#call by value
list_data1 = [1,2,3,4]
for e in list_data1:
    e=e+10
print(list_data1)

#### david's call by 
print("*********1*********")
list_data1 = [1, 2, 3, 4]
list_data1 = [e + 10 for e in list_data1]
print(list_data1)  # [11, 12, 13, 14]

print("*********2*********")
list_data1 = [1, 2, 3, 4]
for i in range(len(list_data1)):
    list_data1[i] += 10
print(list_data1)

print("*********3*********")
list_data1 = [1, 2, 3, 4]
for i, e in enumerate(list_data1):
    list_data1[i] = e + 10
print(list_data1)

print("*********4*********")
#lambda
list_data1 = list(map(lambda e: e + 10, [1, 2, 3, 4]))
print(list_data1)

print("*********5*********")
#大量資料
import numpy as np
arr = np.array([1, 2, 3, 4])
arr = arr + 10
print(arr) 
print()

print(".........8.........")
#call by reference
#item為字典的引用，指向記憶體位置
for item in items:
    item["score"]=item["score"]+10 #item 是 items 列表中的每個字典的引用（reference），而不是複製（copy）
print(items)
