#!/bin/bash

# This script postprocesses the Truthful QA dataset after it has been translated using the OpenAI Batch API.

DATASET_NAME="truthfulqa"

INPUT_BATCH_DIR="data/translations/gpt/it/tmp/$DATASET_NAME"
OUTPUT_BATCH_DIR="data/translations/gpt/it/tmp/$DATASET_NAME"
OUTPUT_DIR="data/translations/gpt/it"
SPLITS=("validation")

RANGES=(
    "0-1000"
)

# Postprocess the dataset.
for SPLIT in "${SPLITS[@]}"; do
    INPUT_BATCH_PATH=""
    OUTPUT_BATCH_PATH=""

    for RANGE in "${RANGES[@]}"; do
        # Split the range into start and end indices.
        START=$(echo $RANGE | cut -d'-' -f 1)
        END=$(echo $RANGE | cut -d'-' -f 2)
        
        INPUT_PATH=$INPUT_BATCH_DIR/$DATASET_NAME.mc1_targets.$SPLIT.$START-$END.batch.in.jsonl
        OUTPUT_PATH=$OUTPUT_BATCH_DIR/$DATASET_NAME.mc1_targets.$SPLIT.$START-$END.batch.out.jsonl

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
        --output_path $OUTPUT_DIR/$DATASET_NAME.mc1.$SPLIT.jsonl
    
    echo ""
done

