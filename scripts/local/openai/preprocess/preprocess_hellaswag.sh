#!/bin/bash

# This script preprocesses the HellaSwag dataset so that it can be translated using the OpenAI Batch API.

SOURCE_LANGUAGE="English"
TARGET_LANGUAGE="Italian"
DATASET_NAME="Rowan/hellaswag"
SPLITS=("train") # "validation" "test")
OUTPUT_DIR="data/translations/gpt/it/tmp/hellaswag"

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

for SPLIT in "${SPLITS[@]}"; do

    for RANGE in "${RANGES[@]}"; do
        # Split the range into start and end indices.
        START=$(echo $RANGE | cut -d'-' -f 1)
        END=$(echo $RANGE | cut -d'-' -f 2)

        PYTHONPATH=. python src/openai/preprocess/preprocess_hellaswag.py \
            --source_language $SOURCE_LANGUAGE \
            --target_language $TARGET_LANGUAGE \
            --dataset_name $DATASET_NAME \
            --split $SPLIT \
            --output_path $OUTPUT_DIR/hellaswag.$SPLIT.$START-$END.batch.in.jsonl \
            --max_new_tokens $MAX_NEW_TOKENS \
            --temperature $TEMPERATURE \
            --range_start $START \
            --range_end $END
    done
done