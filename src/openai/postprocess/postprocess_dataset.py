"""
Postprocess dataset for batch translation with OpenAI Batch API.

Author: Simone Conia

Arguments:
    --input_batch_path: The path to the input batch for the OpenAI Batch API.
    --output_batch_path: The path to the batch generated from OpenAI Batch API.
    --output_path: The path to save the postprocessed dataset to.

Example usage:
    python src/openai/postprocess_dataset.py \
        --input_batch_path data/arc/arc_challenge.test.0-1000.batch.in.jsonl data/arc/arc_challenge.test.1000-2000.batch.in.jsonl \
        --output_batch_path data/arc/arc_challenge.test.0-1000.batch.out.jsonl data/arc/arc_challenge.test.1000-2000.batch.out.jsonl \
        --output_path data/arc/arc_challenge_train_it_postprocessed.jsonl
"""

import argparse
import json

from loguru import logger


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--input_batch_path",
        type=str,
        nargs="+",
        required=True,
        help="The path to the input batch for the OpenAI Batch API.",
    )
    parser.add_argument(
        "--output_batch_path",
        type=str,
        nargs="+",
        required=True,
        help="The path to the batch generated from OpenAI Batch API.",
    )
    parser.add_argument(
        "--output_path",
        type=str,
        required=True,
        help="The path to save the postprocessed dataset to.",
    )
    args = parser.parse_args()

    assert len(args.input_batch_path) == len(
        args.output_batch_path
    ), "The number of input and output batches must be the same."

    postprocessed_dataset = []
    num_samples = 0

    for input_batch_path, output_batch_path in zip(
        args.input_batch_path, args.output_batch_path
    ):
        with open(input_batch_path, "r") as f:
            input_batch = [json.loads(line) for line in f]

        with open(output_batch_path, "r") as f:
            output_batch = [json.loads(line) for line in f]

        for input_sample, output_sample in zip(input_batch, output_batch):
            num_samples += 1
            sample_id = input_sample["custom_id"]

            sample_data = input_sample["body"]["messages"][1]["content"]
            sample_data = json.loads(sample_data)

            input = (
                sample_data["question"]
                if "question" in sample_data
                else sample_data["input"]
            )
            choices = sample_data["choices"] if "choices" in sample_data else None
            passage = sample_data["passage"] if "passage" in sample_data else None
            explanation = (
                sample_data["explanation"] if "explanation" in sample_data else None
            )
            label = sample_data["label"]
            metadata = sample_data["metadata"]

            response = output_sample["response"]
            translation_data = response["body"]["choices"][0]["message"]["content"]

            try:
                translation_data = json.loads(translation_data)
                translation_metadata = translation_data["metadata"]

            except json.JSONDecodeError:
                logger.warning(
                    f"Error decoding JSON for sample {sample_id} in {output_batch_path}"
                )
                continue

            try:
                input_translation = (
                    translation_data["question"]
                    if "question" in translation_data
                    else translation_data["input"]
                )
                choices_translation = (
                    translation_data["choices"]
                    if "choices" in translation_data
                    else None
                )
                passage_translation = (
                    translation_data["passage"]
                    if "passage" in translation_data
                    else None
                )
                explanation_translation = (
                    translation_data["explanation"]
                    if "explanation" in translation_data
                    else None
                )

            except KeyError:
                logger.warning(
                    f"KeyError for sample {sample_id} in {output_batch_path}"
                )
                continue

            if passage is not None and passage_translation is not None:
                metadata["passage"] = passage
                metadata["passage_translation"] = passage_translation

            if explanation is not None and explanation_translation is not None:
                metadata["explanation"] = explanation
                metadata["explanation_translation"] = explanation_translation

            if "activity_label" in metadata:
                if "activity_label" in translation_metadata:
                    activity_label_translation = translation_metadata["activity_label"]
                    metadata["activity_label_translation"] = activity_label_translation
                else:
                    logger.warning(
                        f"activity_label not found in translation_metadata for sample {sample_id} in {output_batch_path}"
                    )
                    continue

            postprocessed_sample = {
                "id": sample_id,
                "input": input,
                "input_translation": input_translation,
                "label": label,
                "metadata": metadata,
            }

            if (choices is None) ^ (choices_translation is None):
                logger.warning(
                    f"Choices do not match for sample {sample_id} in {output_batch_path}"
                )
                continue

            if choices is not None and choices_translation is not None:
                num_choices = len(choices)
                num_choices_translation = len(choices_translation)

                if num_choices != num_choices_translation:
                    logger.warning(
                        f"Number of choices does not match for sample {sample_id} in {output_batch_path}"
                    )
                    continue

                postprocessed_sample["choices"] = choices
                postprocessed_sample["choices_translation"] = choices_translation

            if (
                metadata["category"] == "fill_in_the_blank"
                and "_" not in input_translation
            ):
                logger.warning(
                    f"Fill-in-the-blank question does not contain '_' for sample {sample_id} in {output_batch_path}"
                )
                continue

            postprocessed_dataset.append(postprocessed_sample)

    with open(args.output_path, "w") as f:
        for postprocessed_sample in postprocessed_dataset:
            f.write(json.dumps(postprocessed_sample, ensure_ascii=False) + "\n")

    logger.info(
        f"Postprocessed {len(postprocessed_dataset)} samples out of {num_samples}."
    )
    logger.success(f"Saved postprocessed dataset to {args.output_path}.")


if __name__ == "__main__":
    main()
