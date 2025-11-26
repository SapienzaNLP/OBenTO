#!/bin/bash
SRC_LANG="English"
TGT_LANG="Italian"
MODEL_NAME="Unbabel/TowerInstruct-7B-v0.2"
DEVICE="cuda:0"
DATASET_NAME="gsm8k"
DATASET_CONFIG="main"
SPLITS=("train" "test")

BATCH_SIZE=4
MAX_NEW_TOKENS=1024
BEAM_SIZE=1
LENGTH_PENALTY=1.0
NUM_RETURN_SEQUENCES=1


# Translate the GSM8K dataset from English to Italian.
for SPLIT in "${SPLITS[@]}"; do
    PYTHONPATH=. python src/translation/translate_gsm8k.py \
        --source_language ${SRC_LANG} \
        --target_language ${TGT_LANG} \
        --output_path data/translations/tower/it/gsm8k.${SPLIT}.json \
        --model_name ${MODEL_NAME} \
        --device_map ${DEVICE} \
        --dataset_name ${DATASET_NAME} \
        --dataset_config ${DATASET_CONFIG} \
        --split ${SPLIT} \
        --batch_size ${BATCH_SIZE} \
        --max_new_tokens ${MAX_NEW_TOKENS} \
        --beam_size ${BEAM_SIZE} \
        --length_penalty ${LENGTH_PENALTY} \
        --num_return_sequences ${NUM_RETURN_SEQUENCES} \
        --keep_tmp_files
done