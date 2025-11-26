---
license: cc-by-sa-4.0
task_categories:
- text-generation
language:
- it
- en
size_categories:
- 1K<n<10K
configs:
- config_name: arc_challenge
  data_files:
  - split: train
    path: arc_challenge.train.json
  - split: validation
    path: arc_challenge.validation.json
  - split: test
    path: arc_challenge.test.json
- config_name: arc_easy
  data_files:
  - split: train
    path: arc_easy.train.json
  - split: validation
    path: arc_easy.validation.json
  - split: test
    path: arc_easy.test.json
---

# ARC - Italian (IT)
This dataset is an Italian translation of the [AI2 Reasoning Challenge (ARC)](https://arxiv.org/abs/1803.05457). ARC is a question-answering dataset that requires an understanding of natural language text and reasoning capabilities to answer questions correctly.

## Dataset Details
The dataset consists of multiple-choice questions, where each question is associated with a set of answer choices (up to 5 choices). The task is to choose the correct answer choice based on the context provided in the question.

The dataset includes two versions of the ARC dataset:
* **ARC Challenge:** A more challenging version of the dataset, created by selecting questions that were hard for a set of baseline models.
  * Train: 1,105 rows
  * Validation: 292 rows
  * Test: 1,151 rows
* **ARC Easy:** A simplified version of the dataset.
  * Train: 2,193 rows
  * Validation: 557 rows
  * Test: 2,322 rows

### Differences with the original dataset
* **Did you know that not all the instances in ARC are questions?** In this version, we distinguish between questions and text completions, which are not questions but sentences to complete or with a blank to fill in. You can find both types of instances in the dataset.
* The number of instances in this dataset is smaller than the original dataset due to the translation process, during which some instances were filtered out.

### Languages
This dataset is **fully parallel** between English and Italian. This allows us to have comparable evaluation setups and results across the two languages.

### Translation Process
The translation has been carried out using [🍱 OBenTO-LLM](https://github.com/c-simone/llm-data-translation), an open-source tool for LLM-based translation.
The main motivation for using an open-source LLM is to encourage free, open, reproducible, and transparent research in LLM evaluation.
See [🍱 OBenTO-LLM](https://github.com/c-simone/llm-data-translation) for more details on the translation process.

### Other Information
- **Original dataset by:** [Clark et al.](https://arxiv.org/abs/1803.05457)
- **Translation by:** [Simone Conia](https://scholar.google.com/citations?user=S1tqbTcAAAAJ)
- **Languages:** Italian, English
- **License:** CC BY-SA 4.0

## Dataset Format
This is an example that shows the format of the dataset, where:
* `id`: a unique ID for each sample;
* `category`: type of task, which can be a `question` or a `text_completion`;
* `input_text`: the original English sentence in the dataset;
* `input_text_translation`: the translation of the sentence in Italian;
* `choices`: the original English choices;
* `choice_translations`: the translation of the choices in Italian;
* `gold_index`: the index of the correct answer.

#### Example of a question in ARC
```json
{
  "id": "Mercury_SC_407695",
  "category": "question",
  "input_text": "Juan and LaKeisha roll a few objects down a ramp. They want to see which object rolls the farthest. What should they do so they can repeat their investigation?",
  "input_text_translation": "Juan e LaKeisha fanno scivolare alcuni oggetti giù per una rampa. Vogliono vedere quale oggetto scivola più lontano. Cosa dovrebbero fare per ripetere la loro indagine?",
  "choices": [
    "Put the objects in groups.",
    "Change the height of the ramp.",
    "Choose different objects to roll.",
    "Record the details of the investigation."
  ],
  "choice_translations": [
    "Mettere gli oggetti in gruppi.",
    "Cambiare l'altezza della rampa.",
    "Scegliere oggetti diversi da scivolare.",
    "Registrare i dettagli dell'indagine."
  ],
  "gold_index": 3
}
```

#### Example of a text completion in ARC
```json
{
  "id": "Mercury_7217053",
  "category": "text_completion",
  "input_text": "Biological evolution can occur through all of these except",
  "input_text_translation": "L'evoluzione biologica può avvenire attraverso tutte queste eccezion fatta",
  "choices": [
    "competition.",
    "fossilization.",
    "variation.",
    "adaptation."
  ],
  "choice_translations": [
    "concorrenza.",
    "fossilizzazione.",
    "variazione.",
    "adattamento."
  ],
  "gold_index": 1
}
```

## License
The dataset is distributed under the CC BY-SA 4.0 license.

## Acknowledgements
I would like to thank the authors of the original dataset for making it available to the research community.
I would also like to thank [Future AI Research](https://future-ai-research.it/) for supporting this work and funding my research.

### Special Thanks
My special thanks go to:
* Pere-Lluís Huguet Cabot and Riccardo Orlando for their help with [🍱 OBenTO-LLM](https://github.com/c-simone/llm-data-translation).

## Dataset Card Authors
* [Simone Conia](https://scholar.google.com/citations?user=S1tqbTcAAAAJ): simone.conia@uniroma1.it