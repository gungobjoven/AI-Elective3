import pandas as pd
import snowflake.connector

# Snowflake connection
conn = snowflake.connector.connect(
    user='Joven',
    password='Jovengungob123',
    account='RLLELXZ-GXB17550',
    warehouse='COMPUTE_WH',
    database='AVALANCHE_DB',
    schema='AVALANCHE_SCHEMA',
)

# Query your table
query = "SELECT * FROM reviews_with_sentiment;"
df = pd.read_sql(query, conn)

# Close connection
conn.close()

print(df.head())
