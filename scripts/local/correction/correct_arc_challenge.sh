#!/bin/bash
SRC_LANG="English"
TGT_LANG="Italian"
MODEL_NAME="Unbabel/TowerInstruct-7B-v0.2"
DEVICE="cuda:0"
DATASET_PATHS=(
    "data/translations/it/arc_challenge.train.json"
    "data/translations/it/arc_challenge.validation.json"
    "data/translations/it/arc_challenge.test.json"
)
OUTPUT_PATHS=(
    "data/translations/it/arc_challenge.corrected.train.json"
    "data/translations/it/arc_challenge.corrected.validation.json"
    "data/translations/it/arc_challenge.corrected.test.json"
)

BATCH_SIZE=4
MAX_NEW_TOKENS=512
BEAM_SIZE=1
LENGTH_PENALTY=1.0
NUM_RETURN_SEQUENCES=1


for i in "${!DATASET_PATHS[@]}"; do
    DATASET_PATH=${DATASET_PATHS[$i]}
    OUTPUT_PATH=${OUTPUT_PATHS[$i]}

    PYTHONPATH=. python src/correction/correct_arc.py \
        --source_language ${SRC_LANG} \
        --target_language ${TGT_LANG} \
        --output_path ${OUTPUT_PATH} \
        --model_name ${MODEL_NAME} \
        --device_map ${DEVICE} \
        --dataset_path ${DATASET_PATH} \
        --batch_size ${BATCH_SIZE} \
        --max_new_tokens ${MAX_NEW_TOKENS} \
        --beam_size ${BEAM_SIZE} \
        --length_penalty ${LENGTH_PENALTY} \
        --num_return_sequences ${NUM_RETURN_SEQUENCES}
done