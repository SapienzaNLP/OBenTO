"""
Translate the BBH dataset from English to another language using a Hugging Face model.

Author: Luca Moroni

Arguments:
    --model_name: The name of the model to load as displayed on the Hugging Face model hub.
    --device_map: The device to use for the model.
    --source_language: The source language of the dataset.
    --target_language: The target language to translate the dataset to.
    --dataset_name: The name of the dataset to load.
    --dataset_config: The configuration of the dataset to load.
    --output_path: The path to save the translated dataset to.
    --batch_size: The batch size to use for translation.
    --max_new_tokens: The maximum number of new tokens to generate.
    --beam_size: The number of beams to use for beam search.
    --length_penalty: The length penalty to use for beam search.
    --num_return_sequences: The number of sequences to return for each input.
    --do_sample: Whether to use sampling for generation.
    --early_stopping: Whether to use early stopping for generation.
    --limit_samples: The number of samples to limit the dataset to.

Example usage:
    python src/translation/translate_bbh.py \
        --source_language English \
        --target_language Italian \
        --output_path data/translations/it/bbh.test.json \
        --model_name Unbabel/TowerInstruct-7B-v0.2 \
        --device_map "cuda:0" \
        --dataset_name SaylorTwift/bbh \
        --dataset_config default \
        --batch_size 4 \
        --max_new_tokens 1024 \
        --beam_size 3 \
        --length_penalty 2.5 \
        --num_return_sequences 1
"""

import argparse
import copy
import json
import os
import regex as re
import tqdm

import datasets
import torch
from loguru import logger
from transformers import pipeline
from transformers.pipelines.pt_utils import KeyDataset

from utils.bbh import PROMPTS, REGEXES
from utils.utils import SEPARATORS, TERMINALS


def load_model(
    model_name: str,
    torch_dtype: torch.dtype = torch.bfloat16,
    device_map: str = "auto",
):
    """
    Load a model from the Hugging Face model hub and return a pipeline object.
        :param model_name: The name of the model to load.
        :param torch_dtype: The torch data type to use for the model.
        :param device_map: The device to use for the model.
        :return: A pipeline object for the model.
    """
    pipe = pipeline(
        "text-generation",
        model=model_name,
        torch_dtype=torch_dtype,
        device_map=device_map,
    )
    pipe.tokenizer.padding_side = "left"
    return pipe


def load_dataset(dataset_name: str, config: str = None):
    """
    Load a dataset from the Hugging Face dataset hub.
        :param dataset_name: The name of the dataset to load.
        :param config: The configuration of the dataset to load.
        :return: The loaded dataset.
    """

    dataset = datasets.load_dataset(dataset_name, config)
    return dataset["test"]


def preprocess_sample(sample: dict, idx: int = None, category: str = None):
    """
    Clean a sample from the dataset.
        :param sample: The sample to clean.
        :param idx: The index of the sample in the dataset.
    """
    question = sample["input"].strip()
    target = sample["target"].strip()

    sample_id = f"bbh_{category}_{idx}"

    question = question.strip()

    return {
        "id": sample_id,
        "category": category,
        "question": question,
        "target": target,
    }


def build_prompt(
    sample: dict,
    source_language: str = "English",
    target_language: str = "Italian",
    apply_chat_template_fn=None,
):
    """
    Process a sample from the dataset.
        :param sample: The sample to process.
        :param source_language: The source language of the dataset.
        :param target_language: The target language to translate the dataset to.
        :param apply_chat_template_fn: The function to apply a chat template to the sample.
    """

    # Create a prompt for each question-choice pair.
    outputs = {
        "id": [],
        "category": [],
        "question": [],
        "target": [],
        "model_inputs": [],
    }

    for i in range(len(sample["id"])):
        sample_id = sample["id"][i]
        category = sample["category"][i]
        question = sample["question"][i]
        target = sample["target"][i]

        # Create a prompt for the question-choice pair.
        messages = copy.deepcopy(PROMPTS[target_language][category])
        messages[0]["content"] = messages[0]["content"].format(
            source_language=source_language,
            target_language=target_language,
        )
        
        messages[2]["content"] = messages[2]["content"].format(
            source_language=source_language,
            target_language=target_language,
            question=question,
            target=target,
        )

        # Apply a chat template to the prompt.
        model_inputs = apply_chat_template_fn(
            messages,
            tokenize=False,
            add_generation_prompt=True,
        )

        # Add the model inputs to the outputs.
        outputs["id"].append(sample_id)
        outputs["category"].append(category)
        outputs["question"].append(question)
        outputs["target"].append(target)
        outputs["model_inputs"].append(model_inputs)

    return outputs


def sort_words(answer):
    words = answer.split(" ")
    words.sort()
    return " ".join(words)


def postprocess_translation(translation: str, target_language: str, category: str):
    """
    Post-process a translation generated by the model.
        :param translation: The translation to post-process.
        :param target_language: The target language of the translation.
        :param category: The category of the translation.
        :return: The post-processed translation.
    """
    translation = translation.strip()
    if translation.startswith('"'):
        translation = translation[1:].strip()
    if translation.endswith('"'):
        translation = translation[:-1].strip()

    regex = REGEXES[target_language][category]
    question = ""
    answer = ""

    result = re.search(regex, translation)
    if result:
        question = result.group(1)
        answer = result.group(2)
    else:
        logger.warning(f"Could not extract question and answer from: {translation}")

    question = question.strip()
    answer = answer.strip()

    if category == "word_sorting":
        answer = sort_words(answer)

    return question, answer


def translation_question_script(question: str, category: str):
    if category == "boolean_expressions":
        return question.replace("not", "non").replace("True", "Vero").replace("False", "Falso").replace("is", "è").replace("and", "e").replace("or", "o")
    elif category == "dyck_languages":
        return question.replace("Complete the rest of the sequence, making sure that the parentheses are closed properly. Input:", "Completa il resto della sequenza, assicurandoti che le parentesi siano propriamente chiuse. Input:")
    elif category == "salient_translation_error_detection":
        question = question.replace("The following translations from German to English contain a particular error. That error will be one of the following types: Named Entities: An entity (names, places, locations, etc.) is changed to a different entity. Numerical Values: Numerical values (ordinals or cardinals), dates, and/or units are changed. Modifiers or Adjectives: The modifiers and adjectives pertaining to a noun are changed. Negation or Antonyms: Introduce or remove a negation or change comparatives to their antonyms. Facts: Trivial factual errors not pertaining to the above classes are introduced in the translations. Dropped Content: A significant clause in the translation is removed. Please identify that error.  Source:", "Le seguenti traduzioni dal tedesco all'inglese contengono un errore specifico. Tale errore sarà di uno dei seguenti tipi: Entità nominate: un'entità (nomi, luoghi, località, ecc.) viene modificata in un'entità diversa. Valori numerici: valori numerici (ordinali o cardinali), date e/o unità vengono modificati. Modificatori o aggettivi: i modificatori e gli aggettivi relativi a un nome vengono modificati. Negazione o contrari: introdurre o rimuovere una negazione o modificare i comparativi dei loro contrari. Fatti: errori fattuali banali non pertinenti alle classi sopra indicate vengono introdotti nelle traduzioni. Contenuto eliminato: una proposizione significativa nella traduzione viene rimossa. Si prega di identificare l'errore. Fonte:")
        question = question.replace("The translation contains an error pertaining to\nOptions:\n(A) Modifiers or Adjectives\n(B) Numerical Values\n(C) Negation or Antonyms\n(D) Named Entities\n(E) Dropped Content\n(F) Facts","La traduzione contiene un errore relativo a\nOpzioni:\n(A) Modificatori o aggettivi\n(B) Valori numerici\n(C) Negazione o contrari\n(D) Entità denominate\n(E) Contenuto eliminato\n(F) Fatti")
        return question.replace("Translation: ", "Traduzione: ")
    else:
        return question

def translation_target_script(question: str, category: str):
    if category == "boolean_expressions":
        return question.replace("True", "Vero").replace("False", "Falso")
    else:
        return question


def translate_dataset(
    pipe: pipeline,
    dataset: datasets.Dataset,
    category: str,
    source_language: str,
    target_language: str,
    output_path: str,
    batch_size: int = 1,
    max_new_tokens: int = 1024,
    beam_size: int = 3,
    length_penalty: float = 2.5,
    num_return_sequences: int = 1,
    do_sample: bool = False,
    early_stopping: bool = False,
    separator: str = "<|im_start|>assistant\n",
    terminal: str = "<|im_end|>"
):
    """
    Translate a dataset from a source language to a target language.
        :param pipe: The pipeline object to use for translation.
        :param dataset: The dataset to translate.
        :param source_language: The source language of the dataset.
        :param target_language: The target language to translate the dataset to.
        :param output_path: The path to save the translated dataset to.
        :param batch_size: The batch size to use for translation.
        :param max_new_tokens: The maximum number of new tokens to generate.
        :param beam_size: The number of beams to use for beam search.
        :param length_penalty: The length penalty to use for beam search.
        :param num_return_sequences: The number of sequences to return for each input.
        :param do_sample: Whether to use sampling for generation.
        :param early_stopping: Whether to use early stopping for generation.
        :param separator: String used to separate input prompt and generated text.
        :param terminal: Token added befor EOS, can be empty.
    """


    # Remove any samples with more than max_new_tokens tokens in the question or in one of the choices.
    filtered_dataset = dataset.filter(
        lambda x: len(x["input"].split()) < max_new_tokens
    )

    # Clean and preprocess the dataset.
    preprocessed_dataset = filtered_dataset.map(lambda sample, idx: preprocess_sample(sample, idx, category), with_indices=True)

    if category in ["boolean_expressions", "dyck_languages", "multistep_arithmetic_two", "salient_translation_error_detection"]:
        # Translate the dataset.
        with open(output_path, "wb") as f_out:
            data_index = 0

            for sample in tqdm.tqdm(
                preprocessed_dataset,
                desc="Translating dataset",
                total=len(preprocessed_dataset),
            ):
                
                # translation_script
                translated_question = translation_question_script(sample["question"], category)
                translated_target = translation_target_script(sample["target"], category)

                # Create a translated sample with the generated text.
                translated_sample = {
                    "id": sample["id"],
                    "category": sample["category"],
                    "question": sample["question"],
                    "translated_question": translated_question,
                    "translated_target": translated_target,
                    "target": sample["target"],
                }

                # Convert the translated sample to a JSON string.
                translated_sample_str = json.dumps(
                    translated_sample,
                    ensure_ascii=False,
                )

                # Write the translated sample to the output file.
                f_out.write(f"{translated_sample_str}\n".encode("utf-8"))

                # Increment the data index.
                data_index += 1


    else:
        preprocessed_dataset = preprocessed_dataset.map(
            build_prompt,
            fn_kwargs={
                "source_language": source_language,
                "target_language": target_language,
                "apply_chat_template_fn": pipe.tokenizer.apply_chat_template,
            },
            batched=True,
            remove_columns=dataset.column_names + preprocessed_dataset.column_names,
        )

        # Set the dataset to be a KeyDataset.
        model_inputs = KeyDataset(preprocessed_dataset, key="model_inputs")

        # Create an iterator to generate translations.
        dataloader = pipe(
            model_inputs,
            batch_size=batch_size,
            max_new_tokens=max_new_tokens,
            do_sample=do_sample,
            early_stopping=early_stopping,
            num_return_sequences=num_return_sequences,
            num_beams=beam_size,
            length_penalty=length_penalty,
        )

        # Translate the dataset.
        with open(output_path, "wb") as f_out:
            data_index = 0

            for outputs in tqdm.tqdm(
                dataloader,
                desc="Translating dataset",
                total=len(preprocessed_dataset),
            ):
                for output in outputs:
                    # Get the original sample from the dataset.
                    sample = preprocessed_dataset[data_index]

                    # Only keep the text generated by the model after the <|im_start|>assistant token.
                    generated_text = output["generated_text"].split(separator)[-1]

                    # Remove the <|im_end|> token from the generated text.
                    generated_text = generated_text.replace(terminal, "").strip()

                    # Post-process the generated text.
                    translated_question, translated_target = postprocess_translation(
                        generated_text, target_language, sample["category"]
                    )

                    # Create a translated sample with the generated text.
                    translated_sample = {
                        "id": sample["id"],
                        "category": sample["category"],
                        "question": sample["question"],
                        "translated_question": translated_question,
                        "translated_target": translated_target,
                        "target": sample["target"],
                    }

                    # Convert the translated sample to a JSON string.
                    translated_sample_str = json.dumps(
                        translated_sample,
                        ensure_ascii=False,
                    )

                    # Write the translated sample to the output file.
                    f_out.write(f"{translated_sample_str}\n".encode("utf-8"))

                    # Increment the data index.
                    data_index += 1


def main():
    """
    Translate a dataset from a source language to a target language.
    """

    # Parse the command-line arguments.
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--model_name",
        type=str,
        default="Unbabel/TowerInstruct-7B-v0.2",
        help="The name of the model to load as displayed on the Hugging Face model hub.",
    )
    parser.add_argument(
        "--device_map",
        type=str,
        default="auto",
        help="The device to use for the model.",
    )
    parser.add_argument(
        "--source_language",
        type=str,
        default="English",
        help="The source language of the dataset.",
    )
    parser.add_argument(
        "--target_language",
        type=str,
        required=True,
        help="The target language to translate the dataset to.",
    )
    parser.add_argument(
        "--dataset_name",
        type=str,
        default="SaylorTwift/bbh",
        help="The name of the dataset to load.",
    )
    parser.add_argument(
        "--dataset_config",
        type=str,
        default="default",
        help="The configuration of the dataset to load.",
    )
    parser.add_argument(
        "--output_path",
        type=str,
        required=True,
        help="The path to save the translated dataset to.",
    )
    parser.add_argument(
        "--batch_size",
        type=int,
        default=1,
        help="The batch size to use for translation.",
    )
    parser.add_argument(
        "--max_new_tokens",
        type=int,
        default=512,
        help="The maximum number of new tokens to generate.",
    )
    parser.add_argument(
        "--beam_size",
        type=int,
        default=3,
        help="The number of beams to use for beam search.",
    )
    parser.add_argument(
        "--length_penalty",
        type=float,
        default=2.5,
        help="The length penalty to use for beam search.",
    )
    parser.add_argument(
        "--num_return_sequences",
        type=int,
        default=1,
        help="The number of sequences to return for each input.",
    )
    parser.add_argument(
        "--do_sample",
        action="store_true",
        help="Whether to use sampling for generation.",
    )
    parser.add_argument(
        "--early_stopping",
        action="store_true",
        help="Whether to use early stopping for generation.",
    )
    parser.add_argument(
        "--limit_samples",
        type=int,
        default=None,
        help="The number of samples to limit the dataset to.",
    )
    args = parser.parse_args()

    # Load the model.
    pipe = load_model(args.model_name, device_map=args.device_map)

    # Load the dataset.
    dataset = load_dataset(
        args.dataset_name,
        config=args.dataset_config,
    )

    # Limit the dataset to a specific number of samples if the limit_samples flag is set.
    if args.limit_samples:
        dataset = dataset.select(range(args.limit_samples))

    # Translate the dataset.
    translate_dataset(
        pipe,
        dataset,
        args.dataset_config,
        args.source_language,
        args.target_language,
        args.output_path,
        args.batch_size,
        args.max_new_tokens,
        args.beam_size,
        args.length_penalty,
        args.num_return_sequences,
        args.do_sample,
        args.early_stopping,
        SEPARATORS[args.model_name],
        TERMINALS[args.model_name]
    )

if __name__ == "__main__":
    main()
