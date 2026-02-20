import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv("data of gurugram real Estate.csv")
#print(df.head(5))
#print(df.info())

df=df.drop_duplicates()
df.columns=df.columns.astype(str).str.replace(" ","_").str.lower().str.strip()
# print(df.columns)

df['price'] = df['price'].astype(str).str.replace(",","").astype(float)
df['rate_per_sqft'] = df["rate_per_sqft"].astype(str).str.replace(",","").str.strip().astype(int)
df['status']=df["status"].astype(str).str.strip().str.lower()
df['socity']=df["socity"].astype(str).str.strip().str.lower()
df['company_name']=df["company_name"].astype(str).str.strip().str.lower()
df['flat_type']=df["flat_type"].astype(str).str.strip().str.lower()
df['property_type']=df["property_type"].astype(str).str.strip().str.lower()
df['locality']=df["locality"].astype(str).str.strip().str.lower()
df['builder_name']=df["builder_name"].astype(str).str.strip().str.lower()
df['rera_approval']=df["rera_approval"].astype(str).str.strip().str.lower().map({'approved by rera':True,'not approved by rera':False})

# print(df.info())

#costliest flat price
costliest_flat=df.loc[df['price'].idxmax()]
print(f'Costliest flat is {costliest_flat["price"]}')

#locality with highest avg price
high_avg_locality= df.groupby('locality')['price'].mean().idxmax()
print(f'Locality with highest avg price is{high_avg_locality}')

#locality with highest rate per sqft
high_rate_locality=df.groupby('locality')['rate_per_sqft'].mean().idxmax()
print(f'Locality with highest rate per sqft is {high_rate_locality}')

#ready to move vs under construction pricing
ready_to_move_price=df[df['status']=='ready to move']['price'].mean()
under_construction_price=df[df['status']=='under construction']['price'].mean()
if ready_to_move_price > under_construction_price:
    print(f'Ready to move flats are more expensive with an average price of {ready_to_move_price}')
else:    
    print(f'Under construction flats are more expensive with an average price of{under_construction_price}')

#does rera approval affect price
rera_approved_price=df[df['rera_approval']==True]['price'].mean()
not_rera_approved_price=df[df['rera_approval']==False]['price'].mean()
if rera_approved_price > not_rera_approved_price:
    print('RERA approved flats are more expensive ')
else:    print(f'Non RERA approved flats are more expensive ')   

#does area impact price
sns.scatterplot(x='area',y='price',data=df)
plt.title('Area vs Price')
plt.show()

#most expensive bhk configuration
expensive_bhk = df.groupby('bhk_count')['price'].mean().idxmax()
print(f'Most expensive bhk configuration is {expensive_bhk}')

#costliest property type
costliest_property=df.groupby('flat_type')['price'].mean().idxmax()
print(f'Costliest property type is {costliest_property}')

#builders with higher average price 
top_5_builders = df.groupby('builder_name')['price'].mean().sort_values(ascending=False).head(5)
print("Top 5 builders by average price:",end="")
print(top_5_builders)

#larger homes more expensive per sqft?
sns.scatterplot(x='area',y='rate_per_sqft',data=df)
plt.title('Area vs Rate per sqft')
# plt.show()