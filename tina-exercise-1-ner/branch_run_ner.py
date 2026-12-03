from metaflow import FlowSpec, step, batch, conda_base, Parameter, current, kubernetes
from run_ner import run_ner 
import spacy
import pandas as pd
import os

kconfig_gpu = {
    "service_account": "metaflow-tasks",
    "cpu": 1,
    "memory": 10240,
    "gpu": 1,
    "gpu_vendor": "nvidia",
    "disk": 6144,
    "namespace": "default",
    # "image": "166248964328.dkr.ecr.eu-west-1.amazonaws.com/ai-platform-base:research-experiments-cu12-ner-eval",
    # "image": "166248964328.dkr.ecr.eu-west-1.amazonaws.com/ai-platform-base:research-experiments-cu12-debug-ner",
    "image": "166248964328.dkr.ecr.eu-west-1.amazonaws.com/research-images:ner-experiments-298de52",
    "tolerations": [
        {
            "key": "karpenter.sh/node-pool",
            "operator": "Exists",
            "effect": "NoSchedule",
        }
    ],
    "node_selector": {
        "node.kubernetes.io/instance-type": "g5.xlarge",
    },
    # "annotations": {
    #    "example.com/wants-exclusive-node": "true"
    # }
}



# @conda_base(libraries={'spacy': '3.5.0', 'pandas': '1.5.3'})  # Adjust versions as needed
class NERBranchlow(FlowSpec):

    load_path = Parameter('load_path', default='data/articles.parquet', help='Path to input data file')

    @step
    def start(self):
        # Load the data once
        self.df = pd.read_parquet(self.load_path)
        print(f"Loaded {len(self.df)} records from {self.load_path}")

        # Go to branching step
        self.next(self.ner_trf, self.ner_sm, self.ner_lg)

    @kubernetes(**kconfig_gpu)
    @step
    def ner_trf(self):
        """Run NER with transformer model (e.g. en_core_web_trf)"""
        self.model_name = 'en_core_web_trf'
        self.ner_results = run_ner(df=self.df, model_name=self.model_name)
        self.next(self.join)

    @step
    def ner_sm(self):
        """Run NER with small model (e.g. en_core_web_sm)"""
        self.model_name = 'en_core_web_sm'
        self.ner_results = run_ner(df=self.df, model_name=self.model_name)
        self.next(self.join)

    @step
    def ner_lg(self):
        """Run NER with large model (e.g. en_core_web_lg)"""
        self.model_name = 'en_core_web_lg'
        self.ner_results = run_ner(df=self.df, model_name=self.model_name)
        self.next(self.join)


    @step
    def join(self, inputs):
        # This step joins the branches
        self.results = {inp.model_name: inp.ner_results for inp in inputs}
        print("All NER model runs completed. Results:")
        for model, ner_results in self.results.items():
            save_path = f"data/ner_result_{model}.json"
            ner_results.to_json(save_path, orient='records')
        self.next(self.end)

    @step
    def end(self):
        print("NERFlow completed successfully.")

if __name__ == '__main__':
    NERBranchlow()
