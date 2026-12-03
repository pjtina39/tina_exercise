from metaflow import FlowSpec, step
import spacy
import pandas as pd
import yaml

class NerConllppFlow(FlowSpec):

    @step
    def start(self):
        # Load parameters from YAML file
        with open('metaflow_params.yaml', 'r') as f:
            params = yaml.safe_load(f)
            self.model_names = params['model_name']
            self.chunk_size = params['chunk_size']
            self.batch_size = params['batch_size']
        print(f"Loaded parameters from metaflow_params.yaml")
        print(f"Models: {self.model_names}, Chunk size: {self.chunk_size}, Batch size: {self.batch_size}")

        self.next(self.chunk, foreach='model_names')

    @step
    def chunk(self):
        # For each model, load data and split into chunks
        self.model_name = self.input
        print(f"Processing model: {self.model_name}")

        # Load data once per model
        self.df = pd.read_parquet("data/conllpp_data.parquet")
        # Split data into chunks
        self.chunks = [self.df.iloc[i:i+self.chunk_size] for i in range(0, len(self.df), self.chunk_size)]
        print(f"Created {len(self.chunks)} chunks for model {self.model_name}")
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
        pipeline = nlp.pipe(chunk['text'], batch_size=batch_size)

        # Extract entities
        entities = []
        for doc in pipeline:
            entities.append([{'text': e.text,
                              'label': e.label_,
                              'start': e.start_char,
                              'end': e.end_char} for e in doc.ents])
        
        # Add entities to the chunk
        chunk = chunk.copy()
        chunk['entities'] = entities
        self.result_chunk = chunk  # Assign processed chunk to result_chunk
        self.model_name = model_name
        print(f"{len(entities)} documents in this chunk")
        self.next(self.join_chunks)

    @step
    def join_chunks(self, inputs):
        # Collect results from all chunk branches for this model
        self.result_df = pd.concat([inp.result_chunk for inp in inputs])
        self.model_name = inputs[0].model_name
        self.next(self.join_models)

    @step
    def join_models(self, inputs):
        # This step joins all model branches (can be empty if you just want to save per-model)
        for inp in inputs:
            output_path = f"data/ner_result_{inp.model_name}_conllpp.json"
            inp.result_df.to_json(output_path, orient='records', lines=True)
            print(f"NER results saved to {output_path}")
        self.next(self.end)

    @step
    def end(self):
        print("NER finished.")

if __name__ == '__main__':
    NerConllppFlow()