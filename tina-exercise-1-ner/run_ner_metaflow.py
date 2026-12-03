from metaflow import FlowSpec, step
import spacy
import pandas as pd
import yaml

class NerSplitOnDataFlow(FlowSpec):

    @step
    def start(self):
        # Load parameters from YAML file
        with open('metaflow_params.yaml', 'r') as f:
            params = yaml.safe_load(f)
            self.model_name = params['model_name']
            self.chunk_size = params['chunk_size']
            self.batch_size = params['batch_size']
        print(f"Loaded parameters from metaflow_params.yaml")
        print(f"Model: {self.model_name}, Chunk size: {self.chunk_size}, Batch size: {self.batch_size}")

        # Load data once
        self.df = pd.read_parquet("data/articles.parquet")

        # Split data into chunks for parallel processing
        self.chunks = [self.df.iloc[i:i+self.chunk_size] for i in range(0, len(self.df), self.chunk_size)]
        print(f"Created {len(self.chunks)} chunks for parallel processing")
        self.next(self.run_ner, foreach='chunks')
        

    @step
    def run_ner(self):
        chunk = self.input  # Current data chunk from foreach branch
        model_name = self.model_name  # Model name to use
        batch_size = self.batch_size  # Batch size for processing

        if not spacy.prefer_gpu():
            print(f"GPU not available for model {model_name}. Using CPU.")
        else:
            print(f"Using GPU for model {model_name}.")

        # Load the spaCy model
        nlp = spacy.load(model_name, disable=['tagger', 'parser', 'lemmatizer'])
        # Process in smaller batches within each chunk for memory efficiency
        pipeline = nlp.pipe(chunk['summary'], batch_size=batch_size)

        # Extract entities
        entities = []
        for doc in pipeline:
            entities.append([{'text': e.text,
                              'label': e.label_,
                              'start': e.start_char,
                              'end': e.end_char} for e in doc.ents])
        
        # Add entities to the chunk
        chunk['entities'] = entities
        self.result_chunk = chunk  # Assign processed chunk to result_chunk
        print(f"{len(entities)} documents in this chunk")
        self.next(self.join)

    @step
    def join(self, inputs):
        # Collect results from all branches
        self.result_df = pd.concat([inp.result_chunk for inp in inputs])
        self.model_name = inputs[0].model_name
        self.next(self.end)

    @step
    def end(self):
        # Save results to a JSON file
        output_path = f"data/ner_result_{self.model_name}_metaflow.json"
        self.result_df.to_json(output_path, orient='records', lines=True)
        print(f"NER results saved to {output_path}")

if __name__ == '__main__':
    NerSplitOnDataFlow()