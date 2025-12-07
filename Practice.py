import numpy as np
arr = np.array([1,2,3,4,6,7,8,9])
print(arr)
mat = np.array([[1,2,3],[4,5,6]])
print(mat)
a= np.zeros([3,3])
b= np.ones([2,2])
c = np.random.rand(3,3)
print(a,b,c)
x = np.array([10,20,30])
y= np.array([2,3,4])
print(x*y)
print(x+y)
print(x-y)
import pandas as pd
data ={
    'name':['Shubham','Swati','Sonam','Suman','Jagannath'],
    'age' :[20,25,24,44,50],
    'city':['kerala','pune','mumbai','Up','karanataka'],
    'score':[101,103,105,102,100]
}
df = pd.DataFrame(data)
print(df)
print(df.shape)
print(df.dtypes)
print(df.head(2))
from io import StringIO
text = """id,product,price,quantity
1,pen,10,5
2,book,250,2
3,notebook,50,10
4,eraser,5,20
"""
df1 = pd.read_csv(StringIO(text))
print(df1)
print(df1.describe())
print(df['name']) #for printing a single column
print(df[['name','score']]) #for printing multiple columns
print(df[df['score']>100]) #filtering
print(df.describe())
print(df.loc[1,'city']) #label-based
print(df.iloc[2]) # row wise dikhata hai
df3 =df.copy()
df3.loc[2,'score']= None
print(df3)
print('isnull sum:\n',df3.isnull().sum())
df3['score'] = df3['score'].fillna(df3['score'].mean())
print(df3['score'])
grouped =  df.groupby('city').agg({'age': 'mean','score':'mean'}) # group karne kaaa example
print(grouped)
df3['age_score'] = df3['age'] *df3['score'] #naya column banane ka through example
print(df3)
print('total age_score' , df3['age_score'].sum()) #uss naye column ka total sum nikaal sakte hai
#merging and joining sikhte hai chalo
customer = pd.DataFrame({'cust_id':[1,2,3],'customer_name':['x','y','z']})
order = pd.DataFrame({'cust_id':[1,2,2,3],'order_amount':[100,120,150,180]})
merged = order.merge(customer, on='cust_id', how ='left')
print(merged)
ts_text = """date,value
2025-11-28,10
2025-11-29,15
2025-11-30,8
2025-12-01,12
2025-12-02,20
"""
ts = pd.read_csv(StringIO(ts_text),parse_dates=['date']).set_index('date')
print(ts)
print(ts.resample('W').sum())
df5 = df1.copy()
df1['discounted_Price']= np.where(
    df1['quantity']>5,
    df1['price']*0.9,
    df1['price']
)
print(df1)
df1['is_less_than_50'] = df1['discounted_Price']<50
df1['revenue']=df1['quantity']*df1['price']
groupedby = df1.groupby('is_less_than_50').agg({'revenue':'sum'})
print(groupedby)
df4 = pd.DataFrame({
    'product': ['pen', 'book', 'notebook', 'eraser', 'marker'],
    'price': [10, 250, 50, 5, np.nan],
    'quantity': [5, 2, 10, 20, 15],
    'category': ['stationary', 'stationary', 'stationary', 'stationary', None]
})

print(df4)
print('isnull: sum\n',df4.isnull().sum())
df4['price'] = df4['price'].fillna(df4['price'].mean())
print(df4)
df4.loc[4,'category']='unknown'
df4['revenue'] = df4['price']*df4['quantity']
print(df4)
df4['revenue_bigger_then_300']= df4['revenue']>300
print(df4['revenue_bigger_then_300'])
print(df4[df4['revenue']>300])
print(df4[df4['price']>50])
df5 = pd.DataFrame({
    'product': ['pen', 'book', 'notebook', 'eraser', 'marker','shubham'],
    'supplier': ['A', 'B', 'A', 'C', 'B','J']
})
merging = df5.merge(df4,on='product',how='outer')
print(merging)
print(merging.groupby('supplier')['revenue'].sum())
print(merging.groupby('supplier')['price'].mean())
df4['is_expensive'] = np.where(
    df4['price']>100,
    True,
    False
)
print(df4)
ts1_data = """date,value
2025-11-28,10
2025-11-29,15
2025-11-30,8
2025-12-01,12
2025-12-02,20
"""
ts = pd.read_csv(StringIO(ts1_data),parse_dates=['date']).set_index('date')
print(ts.resample('W').sum())
