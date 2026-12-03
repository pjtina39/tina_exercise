from metaflow import FlowSpec, step, current, S3, project, kubernetes 


@project(named = 'tina-exercise-1-ner')
class NERFlow(FlowSpec):
    """
    This flow runs a Named Entity Recognition (NER) model on a dataset of articles.
    It uses the spaCy library to process the text and extract named entities.
    """

    @step
    def start(self):
        """
        Start the flow and load the dataset.
        """
        self.load_path = "data/articles.parquet"
        self.next(self.run_ner)

    @step
    def run_ner(self):
        """
        Run the NER model on the dataset.
        """
        import spacy
        import pandas as pd

        spacy.require_gpu()

        nlp = spacy.load('en_core_web_trf', disable=['tagger', 'parser', 'lemmatizer'])
        df = pd.read_parquet(self.load_path)
        pipeline = nlp.pipe(df['summary'], batch_size=2)
        entities = []
        for doc in pipeline:
            entities.append([{'text': e.text,
                              'label': e.label_,
                              'start': e.start_char,
                              'end': e.end_char
                              } for e in doc.ents])
        
        self.result = entities
        self.next(self.end)
        # Save the result to S3
        # s3 = S3()
        # s3.put(self.result, 's3://your-bucket-name/ner_result.json')
        # self.result = result
        # self.next(self.end)
    