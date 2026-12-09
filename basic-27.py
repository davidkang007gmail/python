def sell(**price):
    print(price)
print("******1******")
sell(apple=10,ball=15,cat=25)
print("******2******")
data={'arg3':3,'arg2':'two'}
sell(**data)
print("******1******")
data=['arg3','arg2','two']
sell(**data)