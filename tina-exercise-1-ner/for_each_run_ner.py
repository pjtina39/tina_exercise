from metaflow import FlowSpec, step
import spacy
import pandas as pd

class NerForeachFlow(FlowSpec):

    @step
    def start(self):
        # Load data once
        self.df = pd.read_parquet("data/articles.parquet")
        # Define models to run in parallel branches
        self.models = ['en_core_web_trf', 'en_core_web_sm', 'en_core_web_lg']
        self.next(self.run_ner, foreach='models')

    @step
    def run_ner(self):
        model_name = self.input  # model name from foreach branch
        if not spacy.prefer_gpu():
            print(f"GPU not available for model {model_name}. Using CPU.")
        else:
            print(f"Using GPU for model {model_name}.")

        nlp = spacy.load(model_name, disable=['tagger', 'parser', 'lemmatizer'])
        pipeline = nlp.pipe(self.df['summary'], batch_size=2)
        entities = []
        for doc in pipeline:
            entities.append([{'text': e.text,
                              'label': e.label_,
                              'start': e.start_char,
                              'end': e.end_char} for e in doc.ents])
        self.result_df = self.df.copy()
        self.result_df['entities'] = entities
        self.model_name = model_name
        self.next(self.join)

    @step
    def join(self, inputs):
        # Collect results from all branches
        self.results = {inp.model_name: inp.result_df.to_dict(orient='records') for inp in inputs}
        self.next(self.end)

    @step
    def end(self):
        # Save results to JSON files per model
        import json
        for model_name, records in self.results.items():
            output_path = f"data/ner_result_{model_name}.json"
            with open(output_path, 'w') as f:
                json.dump(records, f)
            print(f"NER results saved to {output_path}")

if __name__ == '__main__':
    NerForeachFlow()
