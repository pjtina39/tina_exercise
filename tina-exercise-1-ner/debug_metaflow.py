import yaml

# Check what's in the metaflow_params.yaml
with open('metaflow_params.yaml', 'r') as f:
    params = yaml.safe_load(f)
    print(f"Parameters loaded: {params}")
    print(f"Model name: {params['model_name']}")
    print(f"Expected output file: data/ner_result_{params['model_name']}_metaflow.json")