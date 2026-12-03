import duckdb

setup_query = """
INSTALL AWS; LOAD AWS; 
INSTALL httpfs; LOAD httpfs;
CREATE OR REPLACE SECRET secret (
    TYPE s3,
    PROVIDER credential_chain
);
"""


query = """
select * 
from read_parquet('s3://example-entity-training-bucket/mentions/entity-id=5e682412-f8d6-47e0-b55f-3b7f75a9e0c6/model-id=63d552b3-427a-42f7-9ba9-82e2aa8dd3b4/dataset-id=ec340ced-9f1c-41d7-a318-be2c375e3b3a/**/*')
LIMIT 5;
"""
duckdb.sql(setup_query)
duckdb.sql(query).show()

# from read_parquet('s3://example-entity-training-bucket/labels/entity-id=5e682412-f8d6-47e0-b55f-3b7f75a9e0c6/model-id=63d552b3-427a-42f7-9ba9-82e2aa8dd3b4/dataset-id=ec340ced-9f1c-41d7-a318-be2c375e3b3a/*')