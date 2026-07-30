import pandas as pd
df=pd.read_csv('e_commerce_data.csv',encoding='ISO-8859-1')
pd.set_option('display.max_columns',None)
pd.set_option('display.max_rows',None)
print('--------------------------------------------------')
#Data Cleaning
df=df.dropna(subset=['CustomerID'])
df['CustomerID']=df['CustomerID'].astype(int)
df['Description']=df['Description'].fillna('Unknown')
df['Date']=pd.to_datetime(df['InvoiceDate'],format='mixed',errors='coerce')
df=df.drop_duplicates()
dim_customers = df[['CustomerID','Country']].drop_duplicates(subset=['CustomerID']).reset_index(drop=True)
dim_products = df[['StockCode','Description']].drop_duplicates(subset=['StockCode']).reset_index(drop=True)
fact_sales = df[['InvoiceNo','StockCode','CustomerID','Date','Quantity','UnitPrice']].reset_index(drop=True)
fact_sales['TotalAmount']=fact_sales['Quantity']*fact_sales['UnitPrice']
print(f'Fact_sales : {len(fact_sales)}')
print(fact_sales.shape)
print(dim_products.shape)
print(dim_customers.shape)
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy import create_engine,text
connection_url=URL.create(drivername="mysql+mysqlconnector",username='root',password='Sweet@3012',host='localhost',database='e_commerce_db')
engine=create_engine(connection_url)
with engine.connect() as conn:
    conn.execute(text('drop table if exists dim_customers;'))
    conn.execute(text('drop table if exists fact_sales;'))
    conn.execute(text('drop table if exists dim_products;'))
dim_customers.to_sql(name='dim_customers',con=engine,if_exists='replace', index=False,method='multi')
dim_products.to_sql(name='dim_products',con=engine,if_exists='replace',index=False,method='multi')
fact_sales.to_sql(name='fact_sales',con=engine,if_exists='replace',index=False,chunksize=20000,method='multi')
