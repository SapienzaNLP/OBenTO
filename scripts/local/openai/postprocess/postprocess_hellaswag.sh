#!/bin/bash

# This script postprocesses the HellaSwag dataset after it has been translated using the OpenAI Batch API.

DATASET_NAME="hellaswag"

INPUT_BATCH_DIR="data/translations/gpt/it/tmp/$DATASET_NAME"
OUTPUT_BATCH_DIR="data/translations/gpt/it/tmp/$DATASET_NAME"
OUTPUT_DIR="data/translations/gpt/it"
SPLITS=("train" "validation")

RANGES=(
    "0-1000"
    "1000-2000"
    "2000-3000"
    "3000-4000"
    "4000-5000"
    "5000-6000"
    "6000-7000"
    "7000-8000"
    "8000-9000"
    "9000-10000"
    "29000-30000"
    "30000-31000"
    "31000-32000"
    "32000-33000"
    "33000-34000"
    "34000-35000"
    "35000-36000"
    "36000-37000"
    "37000-38000"
    "38000-39000"
)

# Postprocess the ARC-Challenge dataset.
for SPLIT in "${SPLITS[@]}"; do
    INPUT_BATCH_PATH=""
    OUTPUT_BATCH_PATH=""

    for RANGE in "${RANGES[@]}"; do
        # Split the range into start and end indices.
        START=$(echo $RANGE | cut -d'-' -f 1)
        END=$(echo $RANGE | cut -d'-' -f 2)
        
        INPUT_PATH=$INPUT_BATCH_DIR/$DATASET_NAME.$SPLIT.$START-$END.batch.in.jsonl
        OUTPUT_PATH=$OUTPUT_BATCH_DIR/$DATASET_NAME.$SPLIT.$START-$END.batch.out.jsonl

        # Check if the input and output paths exist.
        if [ ! -f $INPUT_PATH ] || [ ! -f $OUTPUT_PATH ]; then
            continue
        fi

        # Concatenate the input and output paths.
        INPUT_BATCH_PATH="$INPUT_BATCH_PATH $INPUT_PATH"
        OUTPUT_BATCH_PATH="$OUTPUT_BATCH_PATH $OUTPUT_PATH"
    done

    PYTHONPATH=. python src/openai/postprocess/postprocess_dataset.py \
        --input_batch_path $INPUT_BATCH_PATH \
        --output_batch_path $OUTPUT_BATCH_PATH \
        --output_path $OUTPUT_DIR/$DATASET_NAME.$SPLIT.jsonl
    
    echo ""
done

