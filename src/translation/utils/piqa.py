ITALIAN_PROMPTS = {
    "question": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Question: How do you turn on an ipad screen? Answer: Press the lock button."\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": '"Domanda: Come si accende lo schermo di un iPad? Risposta: Premendo il pulsante di sblocco."',
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Question: {input_text} Answer: {choice}"\n{target_language}:"',
        },
    ],
    "text_completion": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "To permanently attach metal legs to a chair, you can... weld the metal together to get it to stay firmly in place."\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": '"Per fissare in modo permanente le gambe di metallo a una sedia, si può... saldare il metallo per farlo rimanere saldamente in posizione."',
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{input_text}... {choice}"\n{target_language}:"',
        },
    ],
    "topic": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Question: How to season raw chicken. Answer: Put seasoning into bowl, then place raw chicken in the bowl and coat with seasoning."\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": '"Domanda: Come condire il pollo crudo. Risposta: Mettere il condimento in una ciotola, poi mettere il pollo crudo nella ciotola e ricoprirlo con il condimento."',
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Question: {input_text} Answer: {choice}"\n{target_language}:"',
        },
    ],
    "property": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Pin: can fit through a grater."\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": '"Spillo: può passare attraverso una grattugia."',
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{input_text}: {choice}"\n{target_language}:"',
        },
    ],
    "unknown": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Question: How do you turn on an ipad screen? Answer: Press the lock button."\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": '"Domanda: Come si accende lo schermo di un iPad? Risposta: Premendo il pulsante di sblocco."',
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Question: {input_text} Answer: {solution}"\n{target_language}:"',
        },
    ],
}

PROMPTS = {
    "Italian": ITALIAN_PROMPTS,
}

ITALIAN_REGEXES = {
    "question": r"[Dd]omand[ae]: (.+?) ?[Rr]ispost[ae]: (.+)",
    "text_completion": r"(.+?)\.\.\. ?(.+)",
    "topic": r"[Dd]omand[ae]: (.+?) ?[Rr]ispost[ae]: (.+)",
    "property": r"(.+?): ?(.+)",
    "unknown": r"[Dd]omand[ae]: (.+?) ?[Rr]ispost[ae]: (.+)",
}

REGEXES = {
    "Italian": ITALIAN_REGEXES,
}
