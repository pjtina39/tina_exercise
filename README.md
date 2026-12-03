# tina_exercise

A collection of Python, data and machine learning exercises: from small coding warm-ups and unit testing up to a named entity recognition (NER) pipeline orchestrated with Metaflow and DVC.

> Data files are not included. Cloud resource names (S3 buckets, AWS profiles, Athena tables) are placeholders, so swap in your own to run the data-loading code.

## Setup

Requires Python 3.12+. Dependencies are managed with [uv](https://docs.astral.sh/uv/):

```bash
uv sync
```

This also installs the spaCy models `en_core_web_sm`, `en_core_web_lg` and `en_core_web_trf`.

## Exercises

### Coding warm-ups

| Folder | What it covers |
|---|---|
| [`hackrank/`](hackrank/) | HackerRank problems (arithmetic operators, if/else, print function), with **pytest** tests in `hackrank/testing/` using `@pytest.mark.parametrize` |
| [`project_euler/`](project_euler/) | Project Euler #1 (multiples of 3 or 5) and #2 (even Fibonacci numbers) |
| [`python_playground/`](python_playground/) | Classes and instance attributes, reading environment variables, querying Athena with `awswrangler` |
| [`docker_example/`](docker_example/) | A minimal Dockerfile that runs a Python script |

Run the tests from the repo root:

```bash
uv run pytest hackrank
```

### Machine learning

| Folder | What it covers |
|---|---|
| [`logistic_regression_titanic/`](logistic_regression_titanic/) | Logistic regression on the Titanic dataset with scikit-learn (scaling, train/test split, evaluation) |
| [`junk_removal/`](junk_removal/) | Loading articles from Athena and exploring them (content length, topics, NER) to spot junk content |
| [`notebooks/automated_training_tests.ipynb`](notebooks/) | Querying entity-model training data in S3 with **DuckDB**, inspecting incorrectly labelled samples, and plotting text embeddings with PCA / t-SNE |
| [`duckdb/`](duckdb/) | Reading partitioned Parquet from S3 with DuckDB and the AWS credential chain |

### Exercise 1: Named entity recognition — [`tina-exercise-1-ner/`](tina-exercise-1-ner/)

Compares three spaCy NER models (`sm`, `lg`, `trf`) on news articles and on the CoNLL++ benchmark.

1. **Load data**: `load_data.py` pulls articles from Athena; `load_conllpp_data.py` loads the CoNLL++ dataset.
2. **Run NER**: `run_ner.py` runs a single model over a Parquet file (CLI arguments `--model_name`, `--load_path`, `--output_path`), using the GPU when available.
3. **Orchestrate**: the same step written as several Metaflow flows to practise different patterns:
   - `branch_run_ner.py`: static branches, one per model (with a Kubernetes GPU config)
   - `for_each_run_ner.py`: `foreach` over models
   - `run_ner_metaflow.py`: `foreach` over data chunks for one model
   - `run_ner_conllpp.py`: `foreach` over models and data chunks on CoNLL++
   - Parameters come from `metaflow_params.yaml`
4. **Reproduce**: `dvc.yaml` / `params.yaml` define the pipeline as DVC stages.
5. **Analyse**: notebooks in `notebook/` compare entity counts across models (`ner_explore.ipynb`) and compute per-type precision/recall/F1 for PER, ORG and LOC against CoNLL++ ground truth (`conllpp_explore.ipynb`).
6. **Extra**: `flair_example.py` tries the Flair NER tagger as an alternative to spaCy.

Run a flow, for example:

```bash
cd tina-exercise-1-ner
uv run python run_ner_conllpp.py show   # print the flow's steps (no data needed)
uv run python run_ner_conllpp.py run    # needs data/conllpp_data.parquet
```

The flows read input from `tina-exercise-1-ner/data/`, which is not included. Create `data/conllpp_data.parquet` (the CoNLL++ dataset) or `data/articles.parquet` before running.

### Visualisation — [`streamlit/`](streamlit/)

Streamlit apps to browse NER output and per-model metrics. They read result files (for example `tina-exercise-1-ner/data/metrics_trf.csv`) produced by the NER exercise, so run that first:

```bash
cd streamlit
uv run streamlit run ner_conllpp_home.py
```
