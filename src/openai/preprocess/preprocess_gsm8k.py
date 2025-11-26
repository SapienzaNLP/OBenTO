"""
Preprocess GSM8K for batch translation with OpenAI Batch API.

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
    python src/preprocess/preprocess_gsm8k.py \
        --source_language English \
        --target_language Italian \
        --dataset_name openai/gsm8k \
        --dataset_config main \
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


def preprocess_sample(
    sample: dict, idx: int = None, id_prefix: str = None, idx_offset: int = 0
):
    """
    Clean a sample from the dataset.
        :param sample: The sample to clean.
        :param idx: The index of the sample in the dataset.
        :param id_prefix: The prefix to add to the sample ID.
        :param idx_offset: The offset to add to the sample index.
        :return: The cleaned sample.
    """
    idx += idx_offset
    if id_prefix:
        # Fill the sample ID with zeros to make it 5 digits long.
        sample_id = f"{id_prefix}-{idx:05d}"
    else:
        sample_id = f"{idx:05d}"

    question = sample["question"].strip()
    answer = sample["answer"].strip()
    category = "question"

    # If ".\n" is present in the question or answer, replace it with ". ".
    question = re.sub(r"\.\n", ". ", question)
    answer = re.sub(r"\.\n", ". ", answer)

    # If "\n" is present in the question or answer, replace it with ". ".
    question = re.sub(r"\n", ". ", question)
    answer = re.sub(r"\n", ". ", answer)

    # Remove consecutive spaces from the question and answer.
    question = re.sub(r"\s+", " ", question)
    answer = re.sub(r"\s+", " ", answer)

    # Remove the annotations between << and >> from the answer.
    answer = re.sub(r"<<.*?>>", "", answer)

    # Split the answer into the explanation and the result.
    explanation, result = answer.split("####")
    explanation = explanation.strip()
    # Assert that the result is not a float.
    assert not re.match(r"\d+\.\d+", result), result
    result = int(result.strip().replace(",", ""))

    # Add a period at the end of the explanation if it is missing.
    if not explanation.endswith("."):
        explanation += "."

    # Create 4 distractors for the correct answer.
    # The distractors are positive integers around the correct answer.
    distractors = [result + i for i in range(-2, 5) if i != 0]
    distractors = [d for d in distractors if d >= 0][:4]
    distractors = [str(d) for d in distractors if d != result]

    return {
        "id": sample_id,
        "input": question,
        "label": str(result),
        "metadata": {
            "category": category,
            "explanation": explanation,
            "distractors": distractors,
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
        "explanation": sample["metadata"]["explanation"],
        "label": sample["label"],
        "metadata": {
            "category": sample["metadata"]["category"],
            "distractors": sample["metadata"]["distractors"],
        },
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
        remove_columns=["id", "input", "label", "metadata"],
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
        default="openai/gsm8k",
        help="The name of the dataset to load.",
    )
    parser.add_argument(
        "--dataset_config",
        type=str,
        default="main",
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
        split=args.split,
        config=args.dataset_config,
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
        fn_kwargs={"id_prefix": f"{args.split}", "idx_offset": args.range_start},
        remove_columns=["question", "answer"],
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
