"""
Preprocess MMLU for batch translation with OpenAI Batch API.

Author: Simone Conia

Arguments:
    --source_language: The source language of the dataset.
    --target_language: The target language to translate the dataset to.
    --dataset_name: The name of the dataset to load.
    --dataset_config: The configuration of the dataset to load.
    --split: The split of the dataset to load.
    --output_path: The path to save the translated dataset to.
    --max_new_tokens: The maximum number of new tokens to generate.
    --temperature: The temperature to use for sampling.
    --range_start: The first sample to preprocess.
    --range_end: The last sample to preprocess.

Example usage:
    python src/preprocess/preprocess_mmlu.py \
        --source_language English \
        --target_language Italian \
        --dataset_name cais/mmlu \
        --dataset_config all \
        --split train \
        --output_path data/translations/it/output.jsonl \
        --max_new_tokens 1024 \
        --temperature 0.0 \
        --range_start 0 \
        --range_end 1000
"""

import argparse
import json
import tqdm
import regex as re

import datasets

from src.openai.utils import GENERATION_DEFAULTS, PROMPTS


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


def preprocess_sample(sample: dict, idx: int = None, id_prefix: str = None):
    """
    Clean a sample from the dataset.
        :param sample: The sample to clean.
        :param idx: The index of the sample in the dataset.
    """
    question = sample["question"].strip()
    choices = sample["choices"]
    label = str(sample["answer"])

    # There are different types of "questions" in the MMLU dataset.
    # - "True questions": they end with a question mark.
    # - "Text completions": they don't end with a period.
    # - "Fill in the blank": they contain underscores in one ore more places.

    if re.search(r"_{3,}", question):
        category = "fill_in_the_blank"

        # Replace one or more underscores with 5 underscores.
        question = re.sub(r"_{3,}", "_____", question)

        # Add a whitespace before and after each underscore if it doesn't already have one and the previous or next character is a letter.
        question = re.sub(r"(?<=\w)_____", " _____", question)
        question = re.sub(r"_____(?=\w)", "_____ ", question)

    elif question.endswith("?") or question.endswith("."):
        category = "question"

        # Capitalize the first letter of the choices.
        choices = [choice[0].upper() + choice[1:] for choice in choices]

    elif not question.endswith("."):
        category = "text_completion"

        # Remove the colon from the end of the question if it has one.
        question = question[:-1] if question.endswith(":") else question

    else:
        category = "unknown"

    # Check every choice and add a period to the end of the correct answer if it doesn't already have one.
    for i, choice in enumerate(choices):
        choice = " ".join(choice.split()).strip()

        # Check if the choice ends with punctuation.
        punctuation_set = {".", "?", "!"}
        if not any(choice.endswith(punctuation) for punctuation in punctuation_set):
            choices[i] = f"{choice}."

    # Remove any extra whitespace from the question.
    question = " ".join(question.split()).strip()

    return {
        "id": f"{id_prefix}-{idx}" if id_prefix else idx,
        "input": question,
        "choices": choices,
        "label": label,
        "metadata": {
            "category": category,
            "subject": sample["subject"].replace("_", " "),
        },
    }


def create_instance(
    sample: dict, source_language: str, target_language: str, generation_defaults: dict
):
    """
    Preprocess a sample for translation.
        :param sample: The sample to preprocess.
        :param source_language: The source language of the sample.
        :param target_language: The target language to translate the sample to.
        :param generation_defaults: The default generation parameters.
        :return: The preprocessed sample.
    """
    # Get the prompt for the target language.
    prompt = PROMPTS[source_language].format(target_language=target_language)

    # Create the JSON object.
    json_object = {
        "question": sample["input"],
        "choices": sample["choices"],
        "label": sample["label"],
        "metadata": sample["metadata"],
    }

    json_object = json.dumps(json_object, ensure_ascii=False)

    # Create conversation.
    messages = [
        {
            "role": "system",
            "content": prompt,
        },
        {
            "role": "user",
            "content": json_object,
        },
    ]

    # Create the instance.
    instance = {
        "custom_id": sample["id"],
        "method": "POST",
        "url": "/v1/chat/completions",
        "body": {
            "model": generation_defaults["model"],
            "max_tokens": generation_defaults["max_tokens"],
            "temperature": generation_defaults["temperature"],
            "messages": messages,
        },
    }

    return instance


def create_batch(
    dataset: datasets.Dataset,
    source_language: str,
    target_language: str,
    generation_defaults: dict,
):
    """
    Preprocess the dataset for batch translation.
        :param dataset: The dataset to preprocess.
        :param source_language: The source language of the dataset.
        :param target_language: The target language to translate the dataset to.
        :param generation_defaults: The default generation parameters.
        :return: The preprocessed dataset.
    """

    # Add the prompt to the dataset.
    dataset = dataset.map(
        create_instance,
        fn_kwargs={
            "source_language": source_language,
            "target_language": target_language,
            "generation_defaults": generation_defaults,
        },
        remove_columns=["id", "input", "choices", "label", "metadata"],
    )

    return dataset


def main():
    """
    Preprocess the dataset for batch translation.
    """

    # Parse the command-line arguments.
    parser = argparse.ArgumentParser()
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
        default="cais/mmlu",
        help="The name of the dataset to load.",
    )
    parser.add_argument(
        "--dataset_config",
        type=str,
        default="all",
        help="The configuration of the dataset to load.",
    )
    parser.add_argument(
        "--split",
        type=str,
        default="train",
        help="The split of the dataset to load.",
    )
    parser.add_argument(
        "--output_path",
        type=str,
        required=True,
        help="The path to save the translated dataset to.",
    )
    parser.add_argument(
        "--model_name",
        type=str,
        default=GENERATION_DEFAULTS["model"],
        help="The name of the model to use for generation.",
    )
    parser.add_argument(
        "--max_new_tokens",
        type=int,
        default=GENERATION_DEFAULTS["max_tokens"],
        help="The maximum number of new tokens to generate.",
    )
    parser.add_argument(
        "--temperature",
        type=float,
        default=GENERATION_DEFAULTS["temperature"],
        help="The temperature to use for sampling.",
    )
    parser.add_argument(
        "--range_start",
        type=int,
        default=None,
        help="The first sample to preprocess.",
    )
    parser.add_argument(
        "--range_end",
        type=int,
        default=None,
        help="The last sample to preprocess.",
    )
    args = parser.parse_args()

    # Load the dataset.
    dataset = load_dataset(
        args.dataset_name,
        config=args.dataset_config,
        split=args.split,
    )

    # Limit the number of samples in the dataset.
    if args.range_start is not None and args.range_end is not None:
        range_start = max(args.range_start, 0)
        if range_start > len(dataset):
            exit()

        range_end = min(args.range_end, len(dataset))
        dataset = dataset.select(range(args.range_start, range_end))

    # Preprocess the dataset.
    dataset = dataset.map(
        preprocess_sample,
        with_indices=True,
        fn_kwargs={"id_prefix": f"{args.dataset_config}-{args.split}"},
        remove_columns=["question", "subject", "answer"],
    )

    generation_defaults = {
        "model": args.model_name,
        "max_tokens": args.max_new_tokens,
        "temperature": args.temperature,
    }

    # Preprocess the dataset for batch translation.
    dataset = create_batch(
        dataset,
        args.source_language,
        args.target_language,
        generation_defaults,
    )

    # Iterate over the dataset and save the preprocessed samples to a JSONL file.
    with open(args.output_path, "w") as f:
        for sample in tqdm.tqdm(dataset, desc="Saving samples"):
            json.dump(sample, f, ensure_ascii=False)
            f.write("\n")


if __name__ == "__main__":
    main()
