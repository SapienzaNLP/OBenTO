---
license: apache-2.0
task_categories:
- text-generation
language:
- it
- en
size_categories:
- 10K<n<100K
configs:
- config_name: winogrande_xl
  data_files:
  - split: train
    path: winogrande_xl.train.json
  - split: validation
    path: winogrande_xl.validation.json
---

# Winogrande - Italian (IT)
This dataset is an Italian translation of [Winogrande](https://arxiv.org/abs/1907.10641). Winogrande is a large-scale dataset for coreference resolution, commonsense reasoning, and world knowledge. It is based on the original Winograd Schema Challenge dataset.

## Dataset Details
The dataset consists of almost 40K examples, each containing a sentence with a blank and two possible fill-in-the-blank options. The task is to choose the correct option that correctly fills in the blank based on the context provided in the sentence, so that the sentence makes sense.

This dataset contains the following splits translated to Italian:
* **Winogrande XL:**
  * Train: 5,000 rows (limited to 5,000 rows due to the dataset size)
  * Validation: 1,267 rows

### Differences with the original dataset
* The number of instances in this dataset is smaller than the original dataset due to the translation process, during which some instances were filtered out.

### Languages
This dataset is **fully parallel** between English and Italian. This allows us to have comparable evaluation setups and results across the two languages.

### Translation Process
The translation has been carried out using [🍱 OBenTO-LLM](https://github.com/c-simone/llm-data-translation), an open-source tool for LLM-based translation.
The main motivation for using an open-source LLM is to encourage free, open, reproducible, and transparent research in LLM evaluation.
See [🍱 OBenTO-LLM](https://github.com/c-simone/llm-data-translation) for more details on the translation process.

### Other Information
- **Original dataset by:** [Sakaguchi et al.](https://arxiv.org/abs/1907.10641)
- **Translation by:** [Simone Conia](https://scholar.google.com/citations?user=S1tqbTcAAAAJ)
- **Languages:** Italian, English
- **License:** Apache 2.0

## Dataset Format
This is an example that shows the format of the dataset, where:
* `id`: a unique ID for each sample in the split;
* `category`: type of task.
* `input_text`: the original English sentence in the dataset;
* `input_text_translation`: the translation of the sentence in Italian;
* `choices`: the original English choices;
* `choice_translations`: the translation of the choices in Italian;
* `gold_index`: the index of the correct answer.

```json
{
  "id": "winogrande_3",
  "category": "fill_in_the_blank",
  "input_text": "Terry tried to bake the eggplant in the toaster oven but the _ was too big.",
  "input_text_translation": "Terry ha provato a cuocere la melanzana nel tostapane, ma la _ era troppo grande.",
  "choices": [
    "eggplant",
    "toaster"
  ],
  "choice_translations": [
    "melanzana",
    "tostapane"
  ],
  "gold_index": 0,
  "metadata": {}
}
```

## License
The dataset is distributed under the Apache 2.0 license.

## Acknowledgements
I would like to thank the authors of the original dataset for making it available to the research community.
I would also like to thank [Future AI Research](https://future-ai-research.it/) for supporting this work and funding my research.

### Special Thanks
My special thanks go to:
* Pere-Lluís Huguet Cabot and Riccardo Orlando for their help with [🍱 OBenTO-LLM](https://github.com/c-simone/llm-data-translation).

## Dataset Card Authors
* [Simone Conia](https://scholar.google.com/citations?user=S1tqbTcAAAAJ): simone.conia@uniroma1.it