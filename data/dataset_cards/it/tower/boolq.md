---
license: cc-by-sa-3.0
task_categories:
- text-generation
language:
- it
- en
size_categories:
- 1K<n<10K
configs:
- config_name: default
  data_files:
  - split: train
    path: boolq.train.json
  - split: validation
    path: boolq.validation.json
---

# BoolQ - Italian (IT)
This dataset is an Italian translation of [BoolQ](https://arxiv.org/abs/1905.10044). BoolQ is a question-answering dataset composed of user queries issued to a search engine.

## Dataset Details
The task is to predict whether the answer to the question is true or false based on the context provided in the question. A text snippet from Wikipedia is provided as the context for each question.

The dataset includes the following splits:
* Train: 9,427 rows
* Validation: 3,270 rows

### Differences with the original dataset
* The questions in the original datasets were not really questions: in this version, we have capitalized the first letter of the questions and added a question mark at the end.
* The number of instances in this dataset is smaller than the original dataset due to the translation process, during which some instances were filtered out.

### Languages
This dataset is **fully parallel** between English and Italian. This allows us to have comparable evaluation setups and results across the two languages.

### Translation Process
The translation has been carried out using [🍱 OBenTO-LLM](https://github.com/c-simone/llm-data-translation), an open-source tool for LLM-based translation.
The main motivation for using an open-source LLM is to encourage free, open, reproducible, and transparent research in LLM evaluation.
See [🍱 OBenTO-LLM](https://github.com/c-simone/llm-data-translation) for more details on the translation process.

### Other Information
- **Original dataset by:** [Clark et al.](https://arxiv.org/abs/1905.10044)
- **Translation by:** [Simone Conia](https://scholar.google.com/citations?user=S1tqbTcAAAAJ)
- **Languages:** Italian, English
- **License:** CC BY-SA 3.0

## Dataset Format
This is an example that shows the format of the dataset, where:
* `id`: a unique ID for each sample;
* `category`: type of task;
* `input_text`: the original English sentence in the dataset;
* `input_text_translation`: the translation of the sentence in Italian;
* `choices`: the original English choices;
* `choice_translations`: the translation of the choices in Italian;
* `label`: whether the answer to the question is true or false.
* `metadata`: additional information about the question, a passage of text that can help answer the question.

#### Example of a question in BoolQ
```json
{
  "id": "boolq_0",
  "category": "question",
  "input_text": "Does ethanol take more energy make that produces?",
  "input_text_translation": "L'etanolo richiede più energia di quella che produce?",
  "label": false,
  "metadata": {
    "passage": "All biomass goes through at least some of these steps: it needs to be grown, collected, dried, fermented, distilled, and burned. All of these steps require resources and an infrastructure. The total amount of energy input into the process compared to the energy released by burning the resulting ethanol fuel is known as the energy balance (or ``energy returned on energy invested''). Figures compiled in a 2007 report by National Geographic Magazine point to modest results for corn ethanol produced in the US: one unit of fossil-fuel energy is required to create 1.3 energy units from the resulting ethanol. The energy balance for sugarcane ethanol produced in Brazil is more favorable, with one unit of fossil-fuel energy required to create 8 from the ethanol. Energy balance estimates are not easily produced, thus numerous such reports have been generated that are contradictory. For instance, a separate survey reports that production of ethanol from sugarcane, which requires a tropical climate to grow productively, returns from 8 to 9 units of energy for each unit expended, as compared to corn, which only returns about 1.34 units of fuel energy for each unit of energy expended. A 2006 University of California Berkeley study, after analyzing six separate studies, concluded that producing ethanol from corn uses much less petroleum than producing gasoline.",
    "passage_translation": "Tutte le biomasse passano attraverso almeno una di queste fasi: devono essere coltivate, raccolte, essiccate, fermentate, distillate e bruciate. Tutte queste fasi richiedono risorse e un'infrastruttura. La quantità totale di energia immessa nel processo rispetto all'energia rilasciata dal bruciare il carburante etanolo risultante è conosciuta come bilancio energetico (o ``energia restituita sull'energia investita''). I dati compilati in un rapporto del 2007 della National Geographic Magazine indicano risultati modesti per l'etanolo da mais prodotto negli Stati Uniti: è richiesta una unità di energia da combustibili fossili per creare 1,3 unità di energia dall'etanolo risultante. Il bilancio energetico per l'etanolo da canna da zucchero prodotto in Brasile è più favorevole, con una unità di energia da combustibili fossili richiesta per creare 8 dall'etanolo. Le stime del bilancio energetico non sono facilmente prodotte, pertanto sono stati generati numerosi rapporti che sono contraddittori. Ad esempio, un sondaggio separato riferisce che la produzione di etanolo dalla canna da zucchero, che richiede un clima tropicale per crescere in modo produttivo, restituisce da 8 a 9 unità di energia per ogni unità spesa, rispetto al mais, che restituisce solo circa 1,34 unità di energia per ogni unità di energia spesa. Uno studio del 2006 dell'Università della California a Berkeley, dopo aver analizzato sei studi separati, ha concluso che la produzione di etanolo da mais utilizza molto meno petrolio rispetto alla produzione di benzina."
  }
}
```

## License
The dataset is distributed under the CC BY-SA 3.0 license.

## Acknowledgements
I would like to thank the authors of the original dataset for making it available to the research community.
I would also like to thank [Future AI Research](https://future-ai-research.it/) for supporting this work and funding my research.

### Special Thanks
My special thanks go to:
* Pere-Lluís Huguet Cabot and Riccardo Orlando for their help with [🍱 OBenTO-LLM](https://github.com/c-simone/llm-data-translation).

## Dataset Card Authors
* [Simone Conia](https://scholar.google.com/citations?user=S1tqbTcAAAAJ): simone.conia@uniroma1.it