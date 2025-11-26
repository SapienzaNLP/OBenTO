ITALIAN_PROMPTS = {
    "question": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "George wants to warm his hands quickly by rubbing them. Which skin surface will produce the most heat? Dry palms."\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": '"George vuole scaldarsi rapidamente le mani strofinandole. Quale superficie cutanea produrrà più calore? I palmi asciutti."',
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{input_text} {choice}"\n{target_language}:',
        },
    ],
    "text_completion": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "A fold observed in layers of sedimentary rock most likely resulted from the... converging of crustal plates."\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": '"Una piega osservata in strati di roccia sedimentaria è molto probabilmente il risultato della... convergenza delle placche crostali."',
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{input_text}... {choice}"\n{target_language}:',
        },
    ],
    "unknown": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "George wants to warm his hands quickly by rubbing them. Which skin surface will produce the most heat? Dry palms."\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": '"George vuole scaldarsi rapidamente le mani strofinandole. Quale superficie cutanea produrrà più calore? I palmi asciutti."',
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{input_text} {choice}"\n{target_language}:',
        },
    ],
}

PROMPTS = {
    "Italian": ITALIAN_PROMPTS,
}

ITALIAN_REGEXES = {
    "question": r"(.+?\?) ?(.+)",
    "text_completion": r"(.+?)\.\.\. (.+)",
    "unknown": r"(.+?\?) ?(.+)",
}

REGEXES = {
    "Italian": ITALIAN_REGEXES,
}
