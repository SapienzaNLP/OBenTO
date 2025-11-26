"""
Translate the BoolQ dataset from English to another language using a Hugging Face model.

Author: Simone Conia

Arguments:
    --model_name: The name of the model to load as displayed on the Hugging Face model hub.
    --device_map: The device to use for the model.
    --source_language: The source language of the dataset.
    --target_language: The target language to translate the dataset to.
    --dataset_name: The name of the dataset to load.
    --dataset_config: The configuration of the dataset to load.
    --split: The split of the dataset to load.
    --output_path: The path to save the translated dataset to.
    --batch_size: The batch size to use for translation.
    --max_new_tokens: The maximum number of new tokens to generate.
    --beam_size: The number of beams to use for beam search.
    --length_penalty: The length penalty to use for beam search.
    --num_return_sequences: The number of sequences to return for each input.
    --do_sample: Whether to use sampling for generation.
    --early_stopping: Whether to use early stopping for generation.
    --keep_tmp_files: Whether to keep temporary files with all the translations.
    --limit_samples: The number of samples to limit the dataset to.

Example usage:
    python src/translation/translate_boolq.py \
        --source_language English \
        --target_language Italian \
        --output_path data/translations/it/boolq.validation.json \
        --model_name Unbabel/TowerInstruct-7B-v0.2 \
        --device_map "cuda:0" \
        --dataset_name google/boolq \
        --split validation \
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

from src.translation.utils.boolq import PROMPTS, REGEXES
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


def load_dataset(dataset_name: str, config: str = None, split: str = "train"):
    """
    Load a dataset from the Hugging Face dataset hub.
        :param dataset_name: The name of the dataset to load.
        :param config: The configuration of the dataset to load.
        :param split: The split of the dataset to load.
        :return: The loaded dataset.
    """
    if config:
        dataset = datasets.load_dataset(dataset_name, config, split=split)
    else:
        dataset = datasets.load_dataset(dataset_name, split=split)
    return dataset


def preprocess_sample(sample: dict, idx: int = None):
    """
    Clean a sample from the dataset.
        :param sample: The sample to clean.
        :param idx: The index of the sample in the dataset.
    """
    sample_id = f"boolq_{idx}"
    category = "question"
    question = sample["question"].strip()
    label = sample["answer"]
    metadata = {
        "passage": sample["passage"].strip(),
    }

    # Uppercase the first letter of the question.
    question = question[0].upper() + question[1:]

    # Add a question mark at the end of the question if it does not end with one.
    if not question.endswith("?"):
        question += "?"

    # Remove double whitespace characters from the question.
    question = re.sub(r"\s+", " ", question)

    return {
        "id": sample_id,
        "category": category,
        "input_text": question,
        "choices": [],
        "label": label,
        "metadata": metadata,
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
        "input_text": [],
        "label": [],
        "metadata": [],
        "model_inputs": [],
    }

    for i in range(len(sample["id"])):
        sample_id = sample["id"][i]
        category = sample["category"][i]
        input_text = sample["input_text"][i]
        label = sample["label"][i]
        metadata = sample["metadata"][i]

        input_texts = [input_text]
        categories = [category]

        if metadata["passage"]:
            input_texts.append(metadata["passage"])
            categories.append("passage")

        for text, text_type in zip(input_texts, categories):
            messages = copy.deepcopy(PROMPTS[target_language][text_type])
            messages[0]["content"] = messages[0]["content"].format(
                source_language=source_language,
                target_language=target_language,
            )
            messages[2]["content"] = messages[2]["content"].format(
                source_language=source_language,
                target_language=target_language,
                input_text=text,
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
            outputs["input_text"].append(input_text)
            outputs["label"].append(label)
            outputs["metadata"].append(metadata)
            outputs["model_inputs"].append(model_inputs)

    return outputs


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

    if category in ["question", "passage"]:
        result = re.search(regex, translation)
        if result:
            question = result.group(1)
        else:
            logger.warning(f"Could not parse: {category}")
    else:
        logger.warning(f"Unknown category: {category}")

    question = question.strip()
    answer = answer.strip()
    return question, answer


def translate_dataset(
    pipe: pipeline,
    dataset: datasets.Dataset,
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
        lambda x: len(x["question"].split()) < max_new_tokens
        and len(x["passage"].split()) < max_new_tokens
    )

    # Clean and preprocess the dataset.
    preprocessed_dataset = filtered_dataset.map(preprocess_sample, with_indices=True)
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
                translated_input_text, _ = postprocess_translation(
                    generated_text, target_language, sample["category"]
                )

                # Create a translated sample with the generated text.
                translated_sample = {
                    "id": sample["id"],
                    "category": sample["category"],
                    "input_text": sample["input_text"],
                    "translated_input_text": translated_input_text,
                    "label": sample["label"],
                    "metadata": sample["metadata"],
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


def merge_translations(input_path: str, output_path: str):
    """
    Merge translations from a temporary file into a single JSONL file.
        :param input_path: The path to the temporary file with all the translations.
        :param output_path: The path to save the merged translations to.
    """
    sample_ids = []
    input_data = {}

    # Read the temporary file with all the translations.
    with open(input_path, "r") as f_in:
        for line in f_in:
            data = json.loads(line)
            sample_id = data["id"]

            # Add the sample ID to the list of sample IDs.
            if sample_id not in sample_ids:
                sample_ids.append(sample_id)

            # Add the data to the input data dictionary.
            if sample_id not in input_data:
                input_data[sample_id] = {
                    "input_text": data["input_text"],
                    "category": data["category"],
                    "input_text_translations": [data["translated_input_text"]],
                    "label": data["label"],
                    "metadata": data["metadata"],
                }
            else:
                input_data[sample_id]["input_text_translations"].append(
                    data["translated_input_text"]
                )

    # Process the output data.
    with open(output_path, "wb") as f_out:
        for sample_id in sample_ids:
            data = input_data[sample_id]
            # The translations should be 1) the input text translation, 2) the passage translation, if present.
            input_text_translation = data["input_text_translations"][0]

            # Check if the input text translation is empty.
            if not input_text_translation:
                logger.warning(
                    f"Input text translation is empty for question ID: {sample_id}"
                )
                continue

            if data["metadata"]["passage"]:
                passage_translation = data["input_text_translations"][1]
            else:
                passage_translation = ""

            # Create a merged sample with the translations.
            output_data = {
                "id": sample_id,
                "category": data["category"],
                "input_text": data["input_text"],
                "input_text_translation": input_text_translation,
                "label": data["label"],
                "metadata": {
                    "passage": data["metadata"]["passage"],
                    "passage_translation": passage_translation,
                },
            }

            # Convert the merged sample to a JSON string in UTF-8 format.
            output_data_str = json.dumps(output_data, ensure_ascii=False)
            f_out.write(f"{output_data_str}\n".encode("utf-8"))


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
        default="google/boolq",
        help="The name of the dataset to load.",
    )
    parser.add_argument(
        "--split",
        type=str,
        default="validation",
        help="The split of the dataset to load.",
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
        "--keep_tmp_files",
        action="store_true",
        help="Whether to keep temporary files with all the translations.",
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
    dataset = load_dataset(args.dataset_name, split=args.split)

    # Limit the dataset to a specific number of samples if the limit_samples flag is set.
    if args.limit_samples:
        dataset = dataset.select(range(args.limit_samples))

    # Create temporary output path for the translated but unmerged JSONL dataset.
    temp_output_path = args.output_path + ".temp"

    # Translate the dataset.
    translate_dataset(
        pipe,
        dataset,
        args.source_language,
        args.target_language,
        temp_output_path,
        args.batch_size,
        args.max_new_tokens,
        args.beam_size,
        args.length_penalty,
        args.num_return_sequences,
        args.do_sample,
        args.early_stopping,
        TERMINALS[args.model_name],
        SEPARATORS[args.model_name]
    )

    # Process the translated dataset and write the merged translations to the output path.
    merge_translations(temp_output_path, args.output_path)

    # Remove the temporary output file if the keep_tmp_files flag is not set.
    if not args.keep_tmp_files:
        logger.info(f"Removing temporary file: {temp_output_path}")
        os.remove(temp_output_path)


if __name__ == "__main__":
    main()
