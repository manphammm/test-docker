#!/usr/bin/env python
# coding: utf-8

# In[23]:


import pandas as pd

year = 2021
month = 1


# In[24]:


pd.__file__


# In[25]:


import pandas as pd

# Read a sample of the data
prefix = 'https://github.com/DataTalksClub/nyc-tlc-data/releases/download/yellow/'
df = pd.read_csv(prefix + f'yellow_tripdata_{year}-{month:02d}.csv.gz', nrows=100)

# Display first rows
df.head()

# Check data types
df.dtypes

# Check data shape
df.shape

df.tail()


# In[26]:


dtype = {
    "VendorID": "Int64",
    "passenger_count": "Int64",
    "trip_distance": "float64",
    "RatecodeID": "Int64",
    "store_and_fwd_flag": "string",
    "PULocationID": "Int64",
    "DOLocationID": "Int64",
    "payment_type": "Int64",
    "fare_amount": "float64",
    "extra": "float64",
    "mta_tax": "float64",
    "tip_amount": "float64",
    "tolls_amount": "float64",
    "improvement_surcharge": "float64",
    "total_amount": "float64",
    "congestion_surcharge": "float64"
}

parse_dates = [
    "tpep_pickup_datetime",
    "tpep_dropoff_datetime"
]

df = pd.read_csv(
    prefix + 'yellow_tripdata_2021-01.csv.gz',
    nrows=100,
    dtype=dtype,
    parse_dates=parse_dates
)


# In[27]:


df


# In[29]:


get_ipython().system('uv add sqlalchemy')


# In[31]:

pg_user =  'root'
pg_pass = 'root'
pg_host = 
pg_db

from sqlalchemy import create_engine
engine = create_engine('postgresql+psycopg://root:root@localhost:5432/ny_taxi')


# In[32]:


df.to_sql(name = 'yellow_taxi_data', con=engine)


# In[34]:


print(pd.io.sql.get_schema(df, name='yellow_taxi_data', con=engine))


# In[37]:


df.head(0).to_sql(name='yellow_taxi_data', con=engine, if_exists='replace')


# In[50]:


df_iter = pd.read_csv(
    prefix + 'yellow_tripdata_2021-01.csv.gz',
    dtype=dtype,
    parse_dates=parse_dates,
    iterator=True,
    chunksize=100000
)


# In[40]:


df = next(df_iter)


# In[41]:


df


# In[49]:


for df_chunk in df_iter:
    print(len(df_chunk))


# In[45]:


from tqdm.auto import tqdm


# In[51]:


for df_chunk in tqdm(df_iter):
    df_chunk.to_sql(name = 'yellow_taxi_data', con = engine, if_exists='append')


# In[47]:





# In[ ]:




