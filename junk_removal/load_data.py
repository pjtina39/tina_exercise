import awswrangler as wr
import uuid
import pandas as pd
import argparse


def read(
    query: str,
    params=None,
    workgroup="my-workgroup",
    max_cache_seconds=60 * 60 * 24 * 7,
    max_cache_query_inspections=2000,
    unload_approach=True,
    ctas_approach=False,
) -> pd.DataFrame:
    """wrapper around AWS Athena

    Args:
        query (str): sql query
        params (dict, optional): mapping of sql parameters to values. Defaults to None.

    Returns:
        pd.DataFrame: pandas DataFrame
    """
    if params is None:
        params = {}
    try:
        return wr.athena.read_sql_query(
            query,
            "articles",
            workgroup=workgroup,
            s3_output=f"s3://example-athena-results/{str(uuid.uuid4())}.parquet",
            unload_approach=unload_approach,
            ctas_approach=ctas_approach,
            athena_cache_settings={
                "max_cache_seconds": max_cache_seconds,
                "max_cache_query_inspections": max_cache_query_inspections,
            },
            params=params,
        )
    except wr.exceptions.EmptyDataFrame:
        return None
    



def load_data(partitondate, limit, media_type):

    query = f"""
    SELECT title, summary, licence_id, content, topics
    FROM "articles"."example_articles_table"
    WHERE story_published_partition_date = '{partitondate}'
          AND media_type in ('{media_type}')
    LIMIT {limit}
    """
    result = read(query)
    print(query)
    return result


if __name__ == "__main__":
    
    #parameters input
    partitiondate = "2025-01-01"
    media_type = "News"
    limit = 10000

    # Load the data
    result = load_data(partitiondate, limit, media_type)
    # Print the result
    print(result)
    save_path = "data/articles.parquet"
    result.to_parquet(save_path, index=False)
    
   
    
