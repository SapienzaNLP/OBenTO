ITALIAN_PROMPTS = {
    "question": [
        {
            "role": "user",
            "content": 'Correct and improve the following translation from {source_language} to {target_language}. Do not add or remove sentences from the text.\n{source_language}: "A student conducts an experiment to determine the average size of acorn that squirrels eat. The student gave several different sizes of acorns to a squirrel. Which action would most likely improve the results?\n1) Change the food source.\n2) Use more than one squirrel.\n3) Increase the number of students.\n4) Shorten the period of observation."\n{target_language}: "Un\'alunna conduce un esperimento per determinare la dimensione media di ghiande che i piccioni mangiano. L\'alunna ha dato diverse dimensioni di ghiande a un piccione. Quale azione migliorerebbe più probabilmente i risultati? \n1) Cambiare la fonte di cibo.\n2) Usare più di un piccione.\n3) Aumenta il numero di studenti.\n4) Accorciare il periodo di osservazione."',
        },
        {
            "role": "assistant",
            "content": "Un'alunna conduce un esperimento per determinare la dimensione media della ghiande che mangiano gli scoiattoli. L'alunna ha dato ghiande di diversa dimensione a uno scoiattolo. Quale azione migliorerebbe più probabilmente i risultati?\n1) Cambiare la fonte di cibo.\n2) Usare più di uno scoiattolo.\n3) Aumentare il numero di alunni.\n4) Accorciare il periodo di osservazione.",
        },
        {
            "role": "user",
            "content": 'Correct and improve the following translation from {source_language} to {target_language}. Do not add or remove sentences from the text.\n{source_language}: "{input_text}\n{choices}"\n{target_language}: "{input_text_translation}\n{choice_translations}"',
        },
    ],
    "text_completion": [
        {
            "role": "user",
            "content": 'Correct and improve the following translation from {source_language} to {target_language}. Do not add or remove sentences from the text.\n{source_language}: "A student conducts an experiment to determine the average size of acorn that squirrels eat. The student gave several different sizes of acorns to a squirrel. Which action would most likely improve the results?\n1) Change the food source.\n2) Use more than one squirrel.\n3) Increase the number of students.\n4) Shorten the period of observation."\n{target_language}: "Un\'alunna conduce un esperimento per determinare la dimensione media di ghiande che i piccioni mangiano. L\'alunna ha dato diverse dimensioni di ghiande a un piccione. Quale azione migliorerebbe più probabilmente i risultati? \n1) Cambiare la fonte di cibo.\n2) Usare più di un piccione.\n3) Aumentare il numero di studenti.\n4) Accorciare il periodo di osservazione."',
        },
        {
            "role": "assistant",
            "content": "Un'alunna conduce un esperimento per determinare la dimensione media della ghiande che mangiano gli scoiattoli. L'alunna ha dato ghiande di diversa dimensione a uno scoiattolo. Quale azione migliorerebbe più probabilmente i risultati? \n1) Cambiare la fonte di cibo.\n2) Usare più di uno scoiattolo.\n3) Aumentare il numero di alunni.\n4) Accorciare il periodo di osservazione.",
        },
        {
            "role": "user",
            "content": 'Correct and improve the following translation from {source_language} to {target_language}. Do not add or remove sentences from the text.\n{source_language}: "{input_text}:\n{choices}"\n{target_language}: "{input_text_translation}:\n{choice_translations}"',
        },
    ],
    "unknown": [
        {
            "role": "user",
            "content": 'Correct and improve the following translation from {source_language} to {target_language}. Do not add or remove sentences from the text.\n{source_language}: "A student conducts an experiment to determine the average size of acorn that squirrels eat. The student gave several different sizes of acorns to a squirrel. Which action would most likely improve the results?\n1) Change the food source.\n2) Use more than one squirrel.\n3) Increase the number of students.\n4) Shorten the period of observation."\n{target_language}: "Un\'alunna conduce un esperimento per determinare la dimensione media di ghiande che i piccioni mangiano. L\'alunna ha dato diverse dimensioni di ghiande a un piccione. Quale azione migliorerebbe più probabilmente i risultati? \n1) Cambiare la fonte di cibo.\n2) Usare più di un piccione.\n3) Aumenta il numero di studenti.\n4) Accorciare il periodo di osservazione."',
        },
        {
            "role": "assistant",
            "content": "Un'alunna conduce un esperimento per determinare la dimensione media della ghiande che mangiano gli scoiattoli. L'alunna ha dato ghiande di diversa dimensione a uno scoiattolo. Quale azione migliorerebbe più probabilmente i risultati? \n1) Cambiare la fonte di cibo.\n2) Usare più di uno scoiattolo.\n3) Aumentare il numero di alunni.\n4) Accorciare il periodo di osservazione.",
        },
        {
            "role": "user",
            "content": 'Correct and improve the following translation from {source_language} to {target_language}. Do not add or remove sentences from the text.\n{source_language}: "{input_text}\n{choices}"\n{target_language}: "{input_text_translation}\n{choice_translations}"',
        },
    ],
}

PROMPTS = {
    "Italian": ITALIAN_PROMPTS,
}

ITALIAN_REGEXES = {
    "question": r"^(.*?\?)\s*((?:\d\)\s.*?\n){2,4}\d\)\s.*?$)",
    "text_completion": r"^(.*?)\:\s*((?:\d\)\s.*?\n){2,4}\d\)\s.*?$)",
    "unknown": r"^(.*?\?)\s*((?:\d\)\s.*?\n){2,4}\d\)\s.*?$)",
}

REGEXES = {
    "Italian": ITALIAN_REGEXES,
}
