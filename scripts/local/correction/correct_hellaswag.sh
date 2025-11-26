#!/bin/bash
SRC_LANG="English"
TGT_LANG="Italian"
MODEL_NAME="Unbabel/TowerInstruct-7B-v0.2"
DEVICE="cuda:0"
DATASET_PATHS=(
    "data/translations/it/hellaswag.validation.wh.json"
    "data/translations/it/hellaswag.validation.an.json"
    "data/translations/it/hellaswag.train.wh.json"
    "data/translations/it/hellaswag.train.an.json"
)
OUTPUT_PATHS=(
    "data/translations/it/hellaswag.corrected.validation.wh.json"
    "data/translations/it/hellaswag.corrected.validation.an.json"
    "data/translations/it/hellaswag.corrected.train.wh.json"
    "data/translations/it/hellaswag.corrected.train.an.json"
)

BATCH_SIZE=1
MAX_NEW_TOKENS=2048
BEAM_SIZE=1
LENGTH_PENALTY=1.0
NUM_RETURN_SEQUENCES=1


for i in "${!DATASET_PATHS[@]}"; do
    DATASET_PATH=${DATASET_PATHS[$i]}
    OUTPUT_PATH=${OUTPUT_PATHS[$i]}

    echo "PYTHONPATH=. python src/correction/correct_hellaswag.py \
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
        --num_return_sequences ${NUM_RETURN_SEQUENCES}"

    PYTHONPATH=. python src/correction/correct_hellaswag.py \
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