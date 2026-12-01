print("........1...........")
# 建立
dict1={"name":"John","age":25,"department":"IT"}
print(dict1)
#新增
dict1["salary"]=50000
print(dict1)
print("........2..........")
dict2={}
dict2["name"]="Mary"
dict2["age"]=30
print(dict2)
print("........3.........")
#走訪每個元素by key
for key in dict1:
    print(f"current key= {key}, value= {dict1[key]}")
# 取值
print(f"John's age: {dict1['age']}")
print(dict2['name'])
#print(dist1['sample']) #error
print(dict1.get('sample')) #None
print(dict1.get('sample','not found')) # not exist assign: "not found"
print(dict1.get('code','No')) #not exist assign : "No"
print("........4........")
#修改
print(dict1)
dict1['name']='Bill'
print(dict1)
print("........5........")
#刪除
del dict1['name']
print(dict1)
print("........6........")
# 取key,藉由key取value
for key in dict1:
    # print(key)
    # print(dict1[key])
    print(f"key= {key}, value= {dict1[key]}")
print("........7........")
# 使用item()
for item in dict1.items():
    print(f"key= {item[0]}, value= {item[1]}")
    print(item)
    print(f"{item[0]}->{dict1[item[0]]}")
print("........8........")
# 使用item()
for key,value in dict1.items():
    print(f"key= {key}, value= {value}")