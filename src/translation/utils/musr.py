ITALIAN_PROMPTS = {
    "question": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Question: Which location is the most likely place Tim would look to find the music sheet given the story? Answer: Marta\'s study room."\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "\"Domanda: In base alla storia, qual è il posto più probabile in cui Tim cercherebbe lo spartito? Risposta: La sala studio di Marta\"",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Question: Who is the most likely murderer? Answer: Mackenzie"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "\"Domanda: Chi è l'assassino più probabile? Risposta: Mackenzie\"",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Question: Given the story, how would you uniquely allocate each person to make sure both tasks are accomplished efficiently? Answer: Animal Caretaker: Alex, Exhibit Cleaner: Mia and Olivia"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "\"Domanda: Data la storia, come assegneresti in modo univoco ogni persona per garantire che entrambi i compiti vengano svolti in modo efficiente? Risposta: Custode degli animali: Alex, Addetto alle pulizie della mostra: Mia e Olivia\"",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Question: {input_text} Answer: {choice}"\n{target_language}:',
        },
    ],
    "narrative": [
        {
            "role": "user",
            "content": 'Translate the following {source_language} text to {target_language}\n{source_language}: {prompt}\n{target_language}:',
        },
    ],
}

PROMPTS = {
    "Italian": ITALIAN_PROMPTS,
}

ITALIAN_REGEXES = {
    "question": r"[Dd]omand[ae]: (.+?) ?[Rr]ispost[ae]: (.+)",
}

REGEXES = {
    "Italian": ITALIAN_REGEXES,
}