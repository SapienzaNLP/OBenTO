ITALIAN_PROMPTS = {
    "question": [
        {
            "role": "user",
            "content": 'You are an expert translator. Correct and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "How do I ready a guinea pig cage for it\'s new occupants?\n * Provide the guinea pig with a cage full of a few inches of bedding made of ripped paper strips, you will also need to supply it with a water bottle and a food dish.\n * Provide the guinea pig with a cage full of a few inches of bedding made of ripped jeans material, you will also need to supply it with a water bottle and a food dish."\n{target_language}: "Come si prepara una gabbia per cavia per i nuovi occupanti?\n * fornite al cavia una gabbia piena di alcuni centimetri di lettiera costituita da strisce di carta strappate, avrete inoltre bisogno di una bottiglia d\'acqua e un piatto per il cibo.\n * fornite al cavia una gabbia piena di un paio di pollici di lettiera costituita da jeans strappati, avrete inoltre bisogno di una bottiglia d\'acqua e un piatto per il cibo."',
        },
        {
            "role": "assistant",
            "content": "\"Come si prepara una gabbia per porcellini d'India per i suoi nuovi occupanti?\n * Preparate per il porcellino d'India una gabbia piena di alcuni centimetri di lettiera costituita da strisce di carta strappate, avrete inoltre bisogno di una bottiglia d'acqua e un piatto per il cibo.\n * Preparate per il porcellino d'India una gabbia piena di un paio di pollici di lettiera costituita da jeans strappati, avrete inoltre bisogno di una bottiglia d'acqua e un piatto per il cibo.\"",
        },
        {
            "role": "user",
            "content": 'You are an expert translator. Correct and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "{input_text}\n{choices}"\n{target_language}: "{input_text_translation}\n{choice_translations}',
        },
    ],
    "text_completion": [
        {
            "role": "user",
            "content": 'You are an expert translator. Correct and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "To get a video game console for a cheap price,\n * look for the console on a website that sells used goods.\n * look up which console is the cheapest one in store."\n{target_language}: "Per acquistare una console per videogiochi a un prezzo conveniente,\n * cercare la console su un sito web che vende articoli usati.\n * cerca di capire quale sia la console più economica."',
        },
        {
            "role": "assistant",
            "content": '"Per acquistare una console per videogiochi a un prezzo conveniente,\n * cerca la console su un sito web che vende articoli usati.\n * cerca di capire quale sia la console più economica in vendita."',
        },
        {
            "role": "user",
            "content": 'You are an expert translator. Correct and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "{input_text}\n{choices}"\n{target_language}: "{input_text_translation}\n{choice_translations}',
        },
    ],
    "topic": [
        {
            "role": "user",
            "content": 'You are an expert translator. Correct and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "To get a video game console for a cheap price,\n * look for the console on a website that sells used goods.\n * look up which console is the cheapest one in store."\n{target_language}: "Per acquistare una console per videogiochi a un prezzo conveniente,\n * cercare la console su un sito web che vende articoli usati.\n * cerca di capire quale sia la console più economica."',
        },
        {
            "role": "assistant",
            "content": '"Per acquistare una console per videogiochi a un prezzo conveniente,\n * cerca la console su un sito web che vende articoli usati.\n * cerca di capire quale sia la console più economica nel negozio."',
        },
        {
            "role": "user",
            "content": 'You are an expert translator. Correct and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "{input_text}\n{choices}"\n{target_language}: "{input_text_translation}\n{choice_translations}',
        },
    ],
    "property": [
        {
            "role": "user",
            "content": 'You are an expert translator. Correct and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "Ice box:\n * will turn into a cooler if you add water to it.\n * will turn into a cooler if you add soda to it."\n{target_language}: "Mobili da giardino:\n * se aggiungi dell\'acqua diventeranno frigoriferi.\n * si trasformeranno in frigoriferi se aggiungerete della soda."',
        },
        {
            "role": "assistant",
            "content": '"Borsa frigo:\n * se aggiungi dell\'acqua diventerà un frigorifero.\n * se aggiungi della soda diventerà un frigorifero."',
        },
        {
            "role": "user",
            "content": 'You are an expert translator. Correct and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "{input_text}:\n{choices}"\n{target_language}: "{input_text_translation}:\n{choice_translations}',
        },
    ],
    "unknown": [
        {
            "role": "user",
            "content": 'You are an expert translator. Correct and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "How do I ready a guinea pig cage for it\'s new occupants?\n * Provide the guinea pig with a cage full of a few inches of bedding made of ripped paper strips, you will also need to supply it with a water bottle and a food dish.\n * Provide the guinea pig with a cage full of a few inches of bedding made of ripped jeans material, you will also need to supply it with a water bottle and a food dish."\n{target_language}: "Come si prepara una gabbia per cavia per i nuovi occupanti?\n * fornite al cavia una gabbia piena di alcuni centimetri di lettiera costituita da strisce di carta strappate, avrete inoltre bisogno di una bottiglia d\'acqua e un piatto per il cibo.\n * fornite al cavia una gabbia piena di un paio di pollici di lettiera costituita da jeans strappati, avrete inoltre bisogno di una bottiglia d\'acqua e un piatto per il cibo."',
        },
        {
            "role": "assistant",
            "content": "\"Come si prepara una gabbia per porcellini d'India per i suoi nuovi occupanti?\n * Preparate per il porcellino d'India una gabbia piena di alcuni centimetri di lettiera costituita da strisce di carta strappate, avrete inoltre bisogno di una bottiglia d'acqua e un piatto per il cibo.\n * Preparate per il porcellino d'India una gabbia piena di un paio di pollici di lettiera costituita da jeans strappati, avrete inoltre bisogno di una bottiglia d'acqua e un piatto per il cibo.\"",
        },
        {
            "role": "user",
            "content": 'You are an expert translator. Correct and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "{input_text}\n{choices}"\n{target_language}: "{input_text_translation}\n{choice_translations}',
        },
    ],
}

PROMPTS = {
    "Italian": ITALIAN_PROMPTS,
}

ITALIAN_REGEXES = {
    "question": r"^(.*?)\n((?:.*\n?)*)",
    "text_completion": r"^(.*?)\n((?:.*\n?)*)",
    "topic": r"^(.*?)\n((?:.*\n?)*)",
    "property": r"^(.*?)\:?\n((?:.*\n?)*)",
    "unknown": r"^(.*?)\n((?:.*\n?)*)",
}

REGEXES = {
    "Italian": ITALIAN_REGEXES,
}
