ITALIAN_PROMPTS = {
    "question": [
        {
            "role": "user",
            "content": 'You are an expert translator. Correct, refine, and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "A robe takes 2 bolts of blue fiber and half that much white fiber. How many bolts in total does it take?\nIt takes 2/2=1 bolt of white fiber. So the total amount of fabric is 2+1=3 bolts of fabric."\n{target_language}: "Per una tunica servono 2 boli di fibra blu e la metà di fibra bianca. Quanti boli servono in totale?\nServono 2/2=1 bullone di fibra bianca. Quindi la quantità totale di tessuto è 2+1=3 bulloni di tessuto."',
        },
        {
            "role": "assistant",
            "content": '"Per una tunica servono 2 boli di fibra blu e la metà di fibra bianca. Quanti boli servono in totale?\nServono 2 / 2 = 1 bolo di fibra bianca. Quindi in totale servono 2 + 1 = 3 boli di tessuto."',
        },
        {
            "role": "user",
            "content": 'You are an expert translator. Correct, refine, and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "{input_text}\n{explanation}"\n{target_language}: "{input_text_translation}\n{explanation_translation}',
        },
    ],
}

PROMPTS = {
    "Italian": ITALIAN_PROMPTS,
}

ITALIAN_REGEXES = {
    "question": r"^(.+?\?)\n? ?(.+)$",
}

REGEXES = {
    "Italian": ITALIAN_REGEXES,
}
