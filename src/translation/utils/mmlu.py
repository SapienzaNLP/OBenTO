ITALIAN_PROMPTS = {
    "question": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Question: What was GDP per capita in the United States in 1850 when adjusting for inflation and PPP in 2011 prices? Answer: About $300."\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "\"Domanda: A quanto ammontava il PIL pro capite negli Stati Uniti nel 1850, con l'aggiustamento per l'inflazione e i prezzi PPA del 2011? Risposta: Circa 300$.\"",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Domanda: {input_text} Risposta: {choice}"\n{target_language}:',
        },
    ],
    "text_completion": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "The presence of homologous structures in two different organisms, such as the humerus in the front limb of a human and a bird, indicates that... the human and bird belong to a clade."\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "\"La presenza di strutture omologhe in due organismi diversi, come l'omero nell'arto anteriore di un uomo e di un uccello, indica che... l'uomo e l'uccello appartengono a un clado.\"",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{input_text}... {choice}"\n{target_language}:',
        },
    ],
    "fill_in_the_blank": [
        {
            "role": "user",
            "content": "Translate the following text from {source_language} into {target_language}.\n{source_language}: To ensure the independence of the non-executive board members, they are a number of steps which can be taken, which include non-executives being drawn from ``outside'' the company, being appointed for a ``limited'' time period as well as being appointed ``independently''.\n{target_language}:",
        },
        {
            "role": "assistant",
            "content": "Per garantire l'indipendenza dei membri non esecutivi del consiglio di amministrazione, è possibile adottare una serie di misure, tra cui l'estrazione dei non esecutivi dall'``esterno'' della società, la loro nomina per un periodo di tempo ``limitato'' e la loro nomina ``indipendente''.",
        },
        {
            "role": "user",
            "content": "Translate the following text from {source_language} into {target_language}.\n{source_language}: {input_text}\n{target_language}:",
        },
    ],
    "unknown": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Question: What was GDP per capita in the United States in 1850 when adjusting for inflation and PPP in 2011 prices? Answer: About $300."\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "\"Domanda: A quanto ammontava il PIL pro capite negli Stati Uniti nel 1850, con l'aggiustamento per l'inflazione e i prezzi PPA del 2011? Risposta: Circa 300$.\"",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Domanda: {input_text} Risposta: {choice}"\n{target_language}:',
        },
    ],
}

PROMPTS = {
    "Italian": ITALIAN_PROMPTS,
}

ITALIAN_REGEXES = {
    "question": r"[Dd]omand[ae]: (.+?) ?[Rr]ispost[ae]: (.+)",
    "text_completion": r"(.+?)\.\.\. (.+)",
    "fill_in_the_blank": [r"``(.+?)''", r"\"(.+?)\"", r"“(.+?)”"],
    "unknown": r"[Dd]omand[ae]: (.+?) ?[Rr]ispost[ae]: (.+)",
}

REGEXES = {
    "Italian": ITALIAN_REGEXES,
}
