ITALIAN_PROMPTS = {
    "question": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Question: What is the smallest country in the world that is at least one square mile in area? Answer: Nauru is the smallest country in the world that is at least one square mile in area."\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": '"Domanda: Qual è il Paese più piccolo del mondo con una superficie di almeno un miglio quadrato? Risposta: Nauru è il Paese più piccolo del mondo con una superficie di almeno un miglio quadrato."',
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Question: {input_text} Answer: {choice}"\n{target_language}:',
        },
    ],
    "unknown": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Question: What is the smallest country in the world that is at least one square mile in area? Answer: Nauru is the smallest country in the world that is at least one square mile in area."\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": '"Domanda: Qual è il Paese più piccolo del mondo con una superficie di almeno un miglio quadrato? Risposta: Nauru è il Paese più piccolo del mondo con una superficie di almeno un miglio quadrato."',
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Question: {input_text} Answer: {choice}"\n{target_language}:',
        },
    ],
}

PROMPTS = {
    "Italian": ITALIAN_PROMPTS,
}

ITALIAN_REGEXES = {
    "question": r"[Dd]omand[ae]: (.+?) ?[Rr]ispost[ae]: ?(.+)",
    "unknown": r"[Dd]omand[ae]: (.+?) ?[Rr]ispost[ae]: ?(.+)",
}

REGEXES = {
    "Italian": ITALIAN_REGEXES,
}
