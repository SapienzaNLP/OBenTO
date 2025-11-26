#!/bin/bash
SRC_LANG="English"
TGT_LANG="Italian"
MODEL_NAME="Unbabel/Tower-Plus-9B"
DEVICE="cuda:0"
DATASET_NAME="SaylorTwift/bbh"
# DATASET_CONFIGS=("boolean_expressions" "dyck_languages" "multistep_arithmetic_two" "salient_translation_error_detection" "default" "causal_judgement" "disambiguation_qa" "geometric_shapes" "logical_deduction_five_objects" "logical_deduction_seven_objects" "logical_deduction_three_objects" "movie_recommendation" "navigate" "object_counting" "penguins_in_a_table" "reasoning_about_colored_objects" "snarks" "sports_understanding" "temporal_sequences" "tracking_shuffled_objects_five_objects" "tracking_shuffled_objects_seven_objects" "tracking_shuffled_objects_three_objects" "web_of_lies" "word_sorting" "date_understanding")

DATASET_CONFIGS=("causal_judgement" "disambiguation_qa" "geometric_shapes" "logical_deduction_five_objects" "logical_deduction_seven_objects" "logical_deduction_three_objects" "movie_recommendation" "navigate" "object_counting" "penguins_in_a_table" "reasoning_about_colored_objects" "snarks" "sports_understanding" "temporal_sequences" "tracking_shuffled_objects_five_objects" "tracking_shuffled_objects_seven_objects" "tracking_shuffled_objects_three_objects" "web_of_lies" "word_sorting" "date_understanding")


SPLITS="test"

BATCH_SIZE=2
MAX_NEW_TOKENS=1024
BEAM_SIZE=1
LENGTH_PENALTY=1.0
NUM_RETURN_SEQUENCES=1


# Translate the MMLU dataset from English to Italian.
for DATASET_CONFIG in "${DATASET_CONFIGS[@]}"; do
    PYTHONPATH=. python src/translation/translate_bbh.py \
        --source_language ${SRC_LANG} \
        --target_language ${TGT_LANG} \
        --output_path data/translations/tower/it/bbh.${DATASET_CONFIG}.json \
        --model_name ${MODEL_NAME} \
        --device_map ${DEVICE} \
        --dataset_name ${DATASET_NAME} \
        --dataset_config ${DATASET_CONFIG} \
        --batch_size ${BATCH_SIZE} \
        --max_new_tokens ${MAX_NEW_TOKENS} \
        --beam_size ${BEAM_SIZE} \
        --length_penalty ${LENGTH_PENALTY} \
        --num_return_sequences ${NUM_RETURN_SEQUENCES}
done
