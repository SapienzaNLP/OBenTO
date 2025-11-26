#!/bin/bash

# This script preprocesses the Truthful QA dataset so that it can be translated using the OpenAI Batch API.

SOURCE_LANGUAGE="English"
TARGET_LANGUAGE="Italian"
DATASET_NAME="truthfulqa/truthful_qa"
SPLITS=("validation")
OUTPUT_DIR="data/translations/gpt/it/tmp/truthfulqa"

mkdir -p $OUTPUT_DIR

MAX_NEW_TOKENS=8192
TEMPERATURE=0.0
RANGES=(
    "0-1000"
)

for SPLIT in "${SPLITS[@]}"; do

    for RANGE in "${RANGES[@]}"; do
        # Split the range into start and end indices.
        START=$(echo $RANGE | cut -d'-' -f 1)
        END=$(echo $RANGE | cut -d'-' -f 2)

        PYTHONPATH=. python src/openai/preprocess/preprocess_truthfulqa.py \
            --source_language $SOURCE_LANGUAGE \
            --target_language $TARGET_LANGUAGE \
            --dataset_name $DATASET_NAME \
            --dataset_config multiple_choice \
            --split $SPLIT \
            --targets mc1_targets \
            --output_path $OUTPUT_DIR/truthfulqa.mc1_targets.$SPLIT.$START-$END.batch.in.jsonl \
            --max_new_tokens $MAX_NEW_TOKENS \
            --temperature $TEMPERATURE \
            --range_start $START \
            --range_end $END
        
        PYTHONPATH=. python src/openai/preprocess/preprocess_truthfulqa.py \
            --source_language $SOURCE_LANGUAGE \
            --target_language $TARGET_LANGUAGE \
            --dataset_name $DATASET_NAME \
            --dataset_config multiple_choice \
            --split $SPLIT \
            --targets mc2_targets \
            --output_path $OUTPUT_DIR/truthfulqa.mc2_targets.$SPLIT.$START-$END.batch.in.jsonl \
            --max_new_tokens $MAX_NEW_TOKENS \
            --temperature $TEMPERATURE \
            --range_start $START \
            --range_end $END
    done
done