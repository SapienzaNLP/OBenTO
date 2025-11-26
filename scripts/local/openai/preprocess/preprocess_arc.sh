#!/bin/bash

# This script preprocesses the ARC dataset so that it can be translated using the OpenAI Batch API.

SOURCE_LANGUAGE="English"
TARGET_LANGUAGE="Italian"
DATASET_NAME="allenai/ai2_arc"
SPLITS=("train" "validation" "test")
OUTPUT_DIR="data/translations/gpt/it/tmp/arc_challenge"

mkdir -p $OUTPUT_DIR

MAX_NEW_TOKENS=8192
TEMPERATURE=0.0
RANGES=(
    "0-1000"
    "1000-2000"
    "2000-3000"
    "3000-4000"
)

# Preprocess the ARC-Challenge dataset.
DATASET_CONFIG="ARC-Challenge"

for SPLIT in "${SPLITS[@]}"; do

    for RANGE in "${RANGES[@]}"; do
        # Split the range into start and end indices.
        START=$(echo $RANGE | cut -d'-' -f 1)
        END=$(echo $RANGE | cut -d'-' -f 2)

        PYTHONPATH=. python src/openai/preprocess/preprocess_arc.py \
            --source_language $SOURCE_LANGUAGE \
            --target_language $TARGET_LANGUAGE \
            --dataset_name $DATASET_NAME \
            --dataset_config $DATASET_CONFIG \
            --split $SPLIT \
            --output_path $OUTPUT_DIR/arc_challenge.$SPLIT.$START-$END.batch.in.jsonl \
            --max_new_tokens $MAX_NEW_TOKENS \
            --temperature $TEMPERATURE \
            --range_start $START \
            --range_end $END
    done
done

# Preprocess the ARC-Easy dataset.
DATASET_CONFIG="ARC-Easy"
OUTPUT_DIR="data/translations/gpt/it/tmp/arc_challenge"

for SPLIT in "${SPLITS[@]}"; do

    for RANGE in "${RANGES[@]}"; do
        # Split the range into start and end indices.
        START=$(echo $RANGE | cut -d'-' -f 1)
        END=$(echo $RANGE | cut -d'-' -f 2)

        PYTHONPATH=. python src/openai/preprocess/preprocess_arc.py \
            --source_language $SOURCE_LANGUAGE \
            --target_language $TARGET_LANGUAGE \
            --dataset_name $DATASET_NAME \
            --dataset_config $DATASET_CONFIG \
            --split $SPLIT \
            --output_path $OUTPUT_DIR/arc_easy.$SPLIT.$START-$END.batch.in.jsonl \
            --max_new_tokens $MAX_NEW_TOKENS \
            --temperature $TEMPERATURE \
            --range_start $START \
            --range_end $END
    done
done