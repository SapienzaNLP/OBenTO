ITALIAN_PROMPTS = {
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
}

PROMPTS = {
    "Italian": ITALIAN_PROMPTS,
}

ITALIAN_REGEXES = {
    "fill_in_the_blank": [r"``(.+?)''", r"\"(.+?)\"", r"“(.+?)”"],
}

REGEXES = {
    "Italian": ITALIAN_REGEXES,
}
