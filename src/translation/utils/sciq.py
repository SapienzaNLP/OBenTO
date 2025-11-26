ITALIAN_PROMPTS = {
    "question": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Question: A frameshift mutation is a deletion or insertion of one or more of what that changes the reading frame of the base sequence? Answer: Nucleotides."\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": '"Domanda: Una mutazione frameshift è una delezione o un\'inserzione di uno o più di cosa che cambia il quadro di lettura della sequenza di basi? Risposta: Nucleotidi."',
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Question: {input_text} Answer: {choice}"\n{target_language}:',
        },
    ],
    "passage": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{passage}"\n{target_language}:',
        }
    ],
}

PROMPTS = {
    "Italian": ITALIAN_PROMPTS,
}

ITALIAN_REGEXES = {
    "question": r"[Dd]omand[ae]: ?(.+?) ?[Rr]ispost[ae]: ?(.+)",
    "passage": r"(.+)",
}

REGEXES = {
    "Italian": ITALIAN_REGEXES,
}
