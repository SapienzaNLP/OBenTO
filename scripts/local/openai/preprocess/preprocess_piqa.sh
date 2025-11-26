#!/bin/bash

# This script preprocesses the PIQA dataset so that it can be translated using the OpenAI Batch API.

SOURCE_LANGUAGE="English"
TARGET_LANGUAGE="Italian"
DATASET_NAME="ybisk/piqa"
SPLITS=("train" "validation")
OUTPUT_DIR="data/translations/gpt/it/tmp/piqa"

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
    "10000-11000"
    "11000-12000"
    "12000-13000"
    "13000-14000"
    "14000-15000"
    "15000-16000"
    "16000-17000"
)

for SPLIT in "${SPLITS[@]}"; do

    for RANGE in "${RANGES[@]}"; do
        # Split the range into start and end indices.
        START=$(echo $RANGE | cut -d'-' -f 1)
        END=$(echo $RANGE | cut -d'-' -f 2)

        PYTHONPATH=. python src/openai/preprocess/preprocess_piqa.py \
            --source_language $SOURCE_LANGUAGE \
            --target_language $TARGET_LANGUAGE \
            --dataset_name $DATASET_NAME \
            --split $SPLIT \
            --output_path $OUTPUT_DIR/piqa.$SPLIT.$START-$END.batch.in.jsonl \
            --max_new_tokens $MAX_NEW_TOKENS \
            --temperature $TEMPERATURE \
            --range_start $START \
            --range_end $END
    done
done