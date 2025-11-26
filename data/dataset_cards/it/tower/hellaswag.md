---
license: mit
task_categories:
- text-generation
language:
- it
- en
size_categories:
- 10K<n<100K
configs:
- config_name: all
  data_files:
  - split: train
    path: hellaswag.train.json
  - split: validation
    path: hellaswag.validation.json
- config_name: wikihow
  data_files:
  - split: train
    path: hellaswag.train.wh.json
  - split: validation
    path: hellaswag.validation.wh.json
- config_name: activitynet
  data_files:
  - split: train
    path: hellaswag.train.an.json
  - split: validation
    path: hellaswag.validation.an.json
---

# HellaSwag - Italian (IT)
This dataset is an Italian translation of [HellaSwag](https://arxiv.org/abs/1905.07830). HellaSwag is a large-scale commonsense reasoning dataset, which requires reading comprehension and commonsense reasoning to predict the correct ending of a sentence.

## Dataset Details
The dataset consists of instances containing a context and a multiple-choice question with four possible answers. The task is to predict the correct ending of the sentence. The dataset is split into a training set and a validation set.

The dataset includes the following splits:
* **All**: this is the full dataset, similar to the original dataset.
    * Train: 39,761 rows
    * Validation: 10,007 rows
* **WikiHow**: this split contains instances from the WikiHow domain.
    * Train: 25,165 rows
    * Validation: 6,799 rows
* **ActivityNet**: this split contains instances from the ActivityNet domain.
    * Train: 14,596 rows
    * Validation: 3,208 rows

### Differences with the original dataset
* **Did you know that HellaSwag contains two very different types of questions?** WikiHow questions are about how-to guides, while ActivityNet questions are about videos. They differ in domain, style, and length (see examples below). In this version, we provide separate splits for each domain.
* The number of instances in this dataset is smaller than the original dataset due to the translation process, during which some instances were filtered out.

### Languages
This dataset is **fully parallel** between English and Italian. This allows us to have comparable evaluation setups and results across the two languages.

### Translation Process
The translation has been carried out using [🍱 OBenTO-LLM](https://github.com/c-simone/llm-data-translation), an open-source tool for LLM-based translation.
The main motivation for using an open-source LLM is to encourage free, open, reproducible, and transparent research in LLM evaluation.
See [🍱 OBenTO-LLM](https://github.com/c-simone/llm-data-translation) for more details on the translation process.

### Other Information
- **Original dataset by:** [Zellers et al.](https://arxiv.org/abs/1905.07830)
- **Translation by:** [Simone Conia](https://scholar.google.com/citations?user=S1tqbTcAAAAJ)
- **Languages:** Italian, English
- **License:** MIT

## Dataset Format
This is an example that shows the format of the dataset, where:
* `id`: a unique ID for each sample;
* `category`: type of task;
* `input_text`: the original English sentence in the dataset;
* `input_text_translation`: the translation of the sentence in Italian;
* `choices`: the original English choices;
* `choice_translations`: the translation of the choices in Italian;
* `gold_index`: the index of the correct answer.

#### Example of a WikiHow question in HellaSwag
```json
{
  "id": "wikihow_1",
  "category": "wikihow",
  "input_text": "[header] How to do monochromatic makeup [title] Choose a base color that complements your skin tone. [step] Colors that work great for the monochromatic look are red, pink, bronze, brown, nude and orange. However, if you are feeling extra adventurous, you can also choose purple, grey, blue or even green as your base color.",
  "input_text_translation": "[intestazione] Come fare il trucco monocromatico [titolo] Scegliete una base colorata che si abbina al vostro tono di pelle. [passaggio] I colori che si adattano bene al trucco monocromatico sono il rosso, il rosa, il bronzo, il marrone, il nude e l'arancione. Tuttavia, se siete avventurose, potete scegliere come base colore viola, grigio, blu o addirittura verde.",
  "choices": [
    "Don't worry if you are wearing different colors all the time, because wearing the same base color everyday will bring more attention to your eyes. [title] Choose a shimmery eyeshadow.",
    "[substeps] Stick to one color or a variety of colors that pair well with your skin tone. For example, if you have fair skin, go for purple and orange.",
    "[substeps] For example, if you have a neutral complexion, choose salmon, yellow or light pink as your base color. If you have a yellowish complexion, go for icy yellow.",
    "The colors that work best for you will depend on whether your skin has warm, cool, or neutral undertones. [substeps] If your skin has greenish, olive, or golden undertones, your skin tone is \" warm."
  ],
  "choice_translations": [
    "Non preoccuparti se indossi colori diversi tutto il tempo, perché indossare lo stesso colore di base ogni giorno attirerà più attenzione sui tuoi occhi. [titolo] Scegli un ombretto scintillante.",
    "[sottopassaggi] Scegliete un colore o una varietà di colori che si abbinano bene al vostro tono di pelle. Ad esempio, se avete la pelle chiara, scegliete il viola e l'arancione.",
    "[sottopassaggi] Ad esempio, se il vostro incarnato è neutro, scegliete salmone, giallo o rosa chiaro come colore di base. Se il vostro incarnato è giallastro, optate per giallo ghiaccio.",
    "I colori che funzionano meglio per te dipendono dal fatto che la tua pelle abbia sfumature calde, fredde o neutre. [sottopasso] Se la tua pelle ha sfumature verdastre, olivastre o dorate, il tuo tono di pelle è \"caldo\"."
  ],
  "gold_index": 3
}
```

#### Example of an ActivityNet question in HellaSwag
```json
{
  "id": "activitynet_1",
  "category": "activitynet",
  "input_text": "A lady walks to a barbell. She bends down and grabs the pole. The lady",
  "input_text_translation": "Una signora si avvicina a un bilanciere. Si inginocchia e afferra il palo. La signora",
  "choices": [
    "swings and lands in her arms.",
    "pulls the barbell forward.",
    "pulls a rope attached to the barbell.",
    "stands and lifts the weight over her head."
  ],
  "choice_translations": [
    "si muove e atterra tra le sue braccia.",
    "tira il bilanciere in avanti.",
    "tira una corda collegata al bilanciere.",
    "si alza e solleva il peso sopra la testa."
  ],
  "gold_index": 3
}
```

## License
The dataset is distributed under the MIT license.

## Acknowledgements
I would like to thank the authors of the original dataset for making it available to the research community.
I would also like to thank [Future AI Research](https://future-ai-research.it/) for supporting this work and funding my research.

### Special Thanks
My special thanks go to:
* Pere-Lluís Huguet Cabot and Riccardo Orlando for their help with [🍱 OBenTO-LLM](https://github.com/c-simone/llm-data-translation).

## Dataset Card Authors
* [Simone Conia](https://scholar.google.com/citations?user=S1tqbTcAAAAJ): simone.conia@uniroma1.it