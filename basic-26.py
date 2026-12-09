def buy(*price):
    print(price)
    
####################################
print("......1......")
buy(1,2,3,4)    # 輸出為tuple格式

data = ("bill",1,"tt")
print("......2......")
buy(*data)  #若格式為tuple,則保持維度，格式仍為tuple

print("......3......")
buy(data)   #會多加一層tuple,傳入值當作元素

list_data = ['biil',1,'tt']
print("......4......")
buy(*list_data)

print("......5......")
buy(list_data)

dict_data={"bill","2","tt"}
print("......6......")
buy(*dict_data)

print("......7......")
buy(dict_data)