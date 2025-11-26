ITALIAN_PROMPTS = {
    "question": [
        {
            "role": "user",
            "content": 'You are an expert translator. Correct, refine, and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "Which mechanism can NOT explain Mercury\'s lack of a permanent atmosphere?\n1) Impact Heating.\n2) Volcanic Heating.\n3) Ablation by the solar wind.\n4) Thermal Escape."\n{target_language}: "Quale meccanismo NON può spiegare il mancamento di un\'atmosfera permanente su Mercury?\n1) Riscaldamento da impatto.\n2) Il riscaldamento vulcanico.\n3) L\'ablazione dal vento solare.\n4) Uscita termica."',
        },
        {
            "role": "assistant",
            "content": "\"Quale meccanismo NON può spiegare la mancanza di un'atmosfera permanente su Mercurio?\n1) Il riscaldamento da impatto.\n2) Il riscaldamento vulcanico.\n3) L'ablazione causata dal vento solare.\n4) La fuga termica.\"",
        },
        {
            "role": "user",
            "content": 'You are an expert translator. Correct, refine, and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "{input_text}\n{choices}"\n{target_language}: "{input_text_translation}\n{choice_translations}',
        },
    ],
    "text_completion": [
        {
            "role": "user",
            "content": 'You are an expert translator. Correct, refine, and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "Which mechanism can NOT explain Mercury\'s lack of a permanent atmosphere?\n1) Impact Heating.\n2) Volcanic Heating.\n3) Ablation by the solar wind.\n4) Thermal Escape."\n{target_language}: "Quale meccanismo NON può spiegare il mancamento di un\'atmosfera permanente su Mercury?\n1) Riscaldamento da impatto.\n2) Il riscaldamento vulcanico.\n3) L\'ablazione dal vento solare.\n4) Uscita termica."',
        },
        {
            "role": "assistant",
            "content": "\"Quale meccanismo NON può spiegare la mancanza di un'atmosfera permanente su Mercurio?\n1) Il riscaldamento da impatto.\n2) Il riscaldamento vulcanico.\n3) L'ablazione causata dal vento solare.\n4) La fuga termica.\"",
        },
        {
            "role": "user",
            "content": 'You are an expert translator. Correct, refine, and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "{input_text}:\n{choices}"\n{target_language}: "{input_text_translation}:\n{choice_translations}',
        },
    ],
    "fill_in_the_blank": [
        {
            "role": "user",
            "content": 'You are an expert translator. Correct, refine, and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "Which mechanism can NOT explain Mercury\'s lack of a permanent atmosphere?\n1) Impact Heating.\n2) Volcanic Heating.\n3) Ablation by the solar wind.\n4) Thermal Escape."\n{target_language}: "Quale meccanismo NON può spiegare il mancamento di un\'atmosfera permanente su Mercury?\n1) Riscaldamento da impatto.\n2) Il riscaldamento vulcanico.\n3) L\'ablazione dal vento solare.\n4) Uscita termica."',
        },
        {
            "role": "assistant",
            "content": "\"Quale meccanismo NON può spiegare la mancanza di un'atmosfera permanente su Mercurio?\n1) Il riscaldamento da impatto.\n2) Il riscaldamento vulcanico.\n3) L'ablazione causata dal vento solare.\n4) La fuga termica.\"",
        },
        {
            "role": "user",
            "content": 'You are an expert translator. Correct, refine, and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "{input_text}\n{choices}"\n{target_language}: "{input_text_translation}\n{choice_translations}',
        },
    ],
    "unknown": [
        {
            "role": "user",
            "content": 'You are an expert translator. Correct, refine, and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "Which mechanism can NOT explain Mercury\'s lack of a permanent atmosphere?\n1) Impact Heating.\n2) Volcanic Heating.\n3) Ablation by the solar wind.\n4) Thermal Escape."\n{target_language}: "Quale meccanismo NON può spiegare il mancamento di un\'atmosfera permanente su Mercury?\n1) Riscaldamento da impatto.\n2) Il riscaldamento vulcanico.\n3) L\'ablazione dal vento solare.\n4) Uscita termica."',
        },
        {
            "role": "assistant",
            "content": "\"Quale meccanismo NON può spiegare la mancanza di un'atmosfera permanente su Mercurio?\n1) Il riscaldamento da impatto.\n2) Il riscaldamento vulcanico.\n3) L'ablazione causata dal vento solare.\n4) La fuga termica.\"",
        },
        {
            "role": "user",
            "content": 'You are an expert translator. Correct, refine, and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "{input_text}\n{choices}"\n{target_language}: "{input_text_translation}\n{choice_translations}',
        },
    ],
}

PROMPTS = {
    "Italian": ITALIAN_PROMPTS,
}

ITALIAN_REGEXES = {
    "question": r"^(.*?[\.\?])\s*((?:\d\)\s.*?\n){2,4}\d\)\s.*?$)",
    "text_completion": r"^(.*?)\:\s*((?:\d\)\s.*?\n){2,4}\d\)\s.*?$)",
    "fill_in_the_blank": r"^(.*?[\.\?])\s*((?:\d\)\s.*?\n){2,4}\d\)\s.*?$)",
    "unknown": r"^(.*?[\.\?])\s*((?:\d\)\s.*?\n){2,4}\d\)\s.*?$)",
}

REGEXES = {
    "Italian": ITALIAN_REGEXES,
}
