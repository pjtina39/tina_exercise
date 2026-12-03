import dvc.api
import pandas as pd

with dvc.api.open(
    path="dvc_data/public_datasets_converted/conllpp/data.parquet",  
    repo="https://github.com/example-org/NER-evaluation.git",
    mode="rb"
) as fd:
    df = pd.read_parquet(fd)

print(df.head())
df.to_parquet("data/conllpp_data.parquet")


