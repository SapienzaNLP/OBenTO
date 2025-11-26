ITALIAN_PROMPTS = {
    "question-answer": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Question: In a parallel universe where a magnet can have an isolated North or South pole, Maxwell’s equations look different. But, specifically, which of those equations are different? Answer: The ones related to the circulation of the electric field and the divergence of the magnetic field."\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "\"Domanda: In un universo parallelo in cui un magnete può avere un polo Nord o Sud isolato, le equazioni di Maxwell appaiono diverse. Ma, nello specifico, quali di queste equazioni sono diverse? Risposta: Quelle relative alla circuitazione del campo elettrico e alla divergenza del campo magnetico.\"",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Domanda: {input_text} Risposta: {choice}"\n{target_language}:',
        },
    ],
    "question-explanation": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Question: trans-cinnamaldehyde was treated with methylmagnesium bromide, forming product 1.\n\n1 was treated with pyridinium chlorochromate, forming product 2.\n\n3 was treated with (dimethyl(oxo)-l6-sulfaneylidene)methane in DMSO at elevated temperature, forming product 3.\n\nhow many carbon atoms are there in product 3?. Answer: trans-cinnamaldehyde was treated with methylmagnesium bromide, forming (E)-4-phenylbut-3-en-2-ol.\n(E)-4-phenylbut-3-en-2-ol was treated with pyridinium chlorochromate, forming (E)-4-phenylbut-3-en-2-one.\n\n(E)-4-phenylbut-3-en-2-one was treated with (dimethyl(oxo)-l6-sulfaneylidene)methane in DMSO at elevated temperature, forming 1-(2-phenylcyclopropyl)ethan-1-one\n\nChemical Formula: C11H12O."\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "\"Domanda: la trans-cinnamaldeide è stata trattata con bromuro di metilmagnesio, formando il prodotto 1.\n\nIl prodotto 1 è stato trattato con clorocromato di piridinio, formando il prodotto 2.\n\nIl prodotto 2 è stato trattato con (dimetil(oxo)-l6-sulfanilidene)metano in DMSO ad alta temperatura, formando il prodotto 3.\n\nQuanti atomi di carbonio ci sono nel prodotto 3?\n\nRisposta: la trans-cinnamaldeide è stata trattata con bromuro di metilmagnesio, formando (E)-4-fenilbut-3-en-2-olo.\n(E)-4-fenilbut-3-en-2-olo è stato trattato con clorocromato di piridinio, formando (E)-4-fenilbut-3-en-2-one.\n\n(E)-4-fenilbut-3-en-2-one è stato trattato con (dimetil(oxo)-l6-sulfanilidene)metano in DMSO ad alta temperatura, formando 1-(2-fenilciclopropil)etan-1-one.\n\nFormula chimica: C11H12O.\"",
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
