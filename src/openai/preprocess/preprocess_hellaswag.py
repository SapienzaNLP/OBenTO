"""
Preprocess HellaSwag for batch translation with OpenAI Batch API.

Author: Simone Conia

Arguments:
    --source_language: The source language of the dataset.
    --target_language: The target language to translate the dataset to.
    --dataset_name: The name of the dataset to load.
    --split: The split of the dataset to load.
    --output_path: The path to save the translated dataset to.
    --max_new_tokens: The maximum number of new tokens to generate.
    --temperature: The temperature to use for sampling.
    --range_start: The first sample to preprocess.
    --range_end: The last sample to preprocess.

Example usage:
    python src/preprocess/preprocess_hellaswag.py \
        --source_language English \
        --target_language Italian \
        --dataset_name Rowan/hellaswag \
        --split train \
        --output_path data/output.jsonl \
        --max_new_tokens 8192 \
        --temperature 0.0 \
        --range_start 0 \
        --range_end 1000
"""

import argparse
import json
import tqdm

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


def preprocess_sample(sample: dict, idx: int = None):
    """
    Clean a sample from the dataset.
        :param sample: The sample to clean.
        :param idx: The index of the sample in the dataset.
    """
    id = sample["ind"]
    choices = sample["endings"]
    label = sample["label"]

    # There are different types of "questions" in the Hellaswag dataset.

    if "activitynet" in sample["source_id"]:
        category = "activitynet"
        ctx_a = sample["ctx_a"]
        ctx_b = sample["ctx_b"]

        # Remove any extra whitespace from the context.
        ctx_a = " ".join(ctx_a.split())
        ctx_b = " ".join(ctx_b.split())

        # Capitalize the first letter of the context.
        ctx_a = ctx_a[0].upper() + ctx_a[1:]
        ctx_b = ctx_b[0].upper() + ctx_b[1:]

        # Add a period at the end of the context if it does not end with punctuation.
        if not ctx_a.endswith((".", "!", "?")):
            ctx_a += "."

        # Concatenate the two contexts together.
        input = f"{ctx_a} {ctx_b}"

    else:
        category = "wikihow"
        ctx = sample["ctx"]

        # Remove any extra whitespace from the context.
        input = " ".join(ctx.split())

    # Remove any extra whitespace from the choices.
    choices = [choice.strip() for choice in choices]

    return {
        "id": id,
        "input": input,
        "choices": choices,
        "label": label,
        "metadata": {
            "category": category,
            "activity_label": sample["activity_label"],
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
        "input": sample["input"],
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
        "custom_id": str(sample["id"]),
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
        remove_columns=[
            "id",
            "input",
            "choices",
            "label",
            "metadata",
            "source_id",
            "split",
            "split_type",
        ],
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
        default="Rowan/hellaswag",
        help="The name of the dataset to load.",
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
        split=args.split,
    )

    # Limit the number of samples in the dataset.
    if args.range_start is not None and args.range_end is not None:
        dataset = dataset.select(range(args.range_start, args.range_end))

    # Preprocess the dataset.
    dataset = dataset.map(
        preprocess_sample,
        remove_columns=[
            "ind",
            "ctx",
            "ctx_a",
            "ctx_b",
            "endings",
            "label",
            "activity_label",
        ],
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
