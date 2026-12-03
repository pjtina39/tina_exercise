import spacy
import pandas as pd
import os
import json
import argparse

def run_ner(df, model_name):
    if not spacy.prefer_gpu():
        print("GPU not available. Falling back to CPU.")
    else:
        print("Using GPU.")

    # Load the specified model
    nlp = spacy.load(model_name, disable=['tagger', 'parser', 'lemmatizer'])

    print('spacy loaded')

    pipeline = nlp.pipe(df['summary'], batch_size=2)

    print('nlp pipe finishes')

    entities = []
    for doc in pipeline:
        print((doc.ents[0].label_, doc.ents[0].start_char, doc.ents[0].end_char) if doc.ents else None)
        entities.append([{'text': e.text,
                          'label': e.label_,
                          'start': e.start_char,
                          'end': e.end_char
                          } for e in doc.ents])
    df['entities'] = entities
    return df
    


if __name__ == "__main__":
    # Parse arguments
    parser = argparse.ArgumentParser()
    parser.add_argument('--model_name', type=str, required=True, help='Name of the SpaCy model to use (e.g., en_core_web_trf or en_core_web_sm)')
    parser.add_argument('--load_path', type=str, default="data/articles.parquet", help='Path to the input data file')
    parser.add_argument('--output_path', type=str, default="data/ner_result.json", help='Path to save the NER results')
    args = parser.parse_args()

    print('Parsing argument finishes') #debug using print statement


    # Load the data
    df = pd.read_parquet(args.load_path)

    print('parquet file read in')

    # Run NER
    result = run_ner(df, args.model_name)
    result.to_json(args.output_path, orient='records')

    print(f"NER results saved to {args.output_path}")
