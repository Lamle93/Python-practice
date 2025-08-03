import pandas as pd 
import numpy as np
df = pd.read_csv('chipotle.tsv', sep='\t')
print(df.head(5))
df.shape
print(df.shape)
print(df.info())
print(df.columns)
print(df.describe())
print((df.loc[(df.quantity == 15) | (df.item_name == 'Natucket')]))
print(df.loc[(df.quantity == 6) | (df.item_name == 'Chicken Bowl')])
print(df.loc[(df.quantity == 1) | (df.item_name == 'Veggie Bowl')])

print(df.iloc[3:11])
print(df.iloc[5:10], df.iloc[10:15])
print(type(df.iloc[3:11]))

x = df.iloc[3:11, :-1]
y = df.iloc[5:13, -1]
print(x)
print(y)
print(x.shape)
print(all)

print(df.item_price.dtype)

df.item_price = df.item_price.apply(lambda x: float(x.replace('$', '')))
print(df.item_price)
print(df.item_price.dtype)
print(df.head())
df['total_price'] = df['item_price'] * df['quantity']
print(df.head())

revenue = df.total_price.sum()
print(revenue)

e= df.groupby('item_name').quantity.sum()
print(e)
print(e.sort_values(ascending=False))

df.item_name.value_counts().count()
print(df.item_name.value_counts().head(10))

df.item_name.nunique()
print(df.item_name.nunique())


# NumPy: THƯ VIỆN SỐ HỌC
