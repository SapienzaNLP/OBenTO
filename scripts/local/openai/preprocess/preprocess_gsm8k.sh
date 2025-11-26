#!/bin/bash

# This script preprocesses the GSM8K dataset so that it can be translated using the OpenAI Batch API.

SOURCE_LANGUAGE="English"
TARGET_LANGUAGE="Italian"
DATASET_NAME="openai/gsm8k"
SPLITS=("train" "test")
OUTPUT_DIR="data/translations/gpt/it/tmp/gsm8k"

mkdir -p $OUTPUT_DIR

MAX_NEW_TOKENS=8192
TEMPERATURE=0.0
RANGES=(
    "0-1000"
    "1000-2000"
    "2000-3000"
    "3000-4000"
    "4000-5000"
    "5000-6000"
    "6000-7000"
    "7000-8000"
)

for SPLIT in "${SPLITS[@]}"; do

    for RANGE in "${RANGES[@]}"; do
        # Split the range into start and end indices.
        START=$(echo $RANGE | cut -d'-' -f 1)
        END=$(echo $RANGE | cut -d'-' -f 2)

        PYTHONPATH=. python src/openai/preprocess/preprocess_gsm8k.py \
            --source_language $SOURCE_LANGUAGE \
            --target_language $TARGET_LANGUAGE \
            --dataset_name $DATASET_NAME \
            --split $SPLIT \
            --output_path $OUTPUT_DIR/gsm8k.$SPLIT.$START-$END.batch.in.jsonl \
            --max_new_tokens $MAX_NEW_TOKENS \
            --temperature $TEMPERATURE \
            --range_start $START \
            --range_end $END
    done
done