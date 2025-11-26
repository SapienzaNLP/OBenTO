ITALIAN_PROMPTS = {
    "activitynet": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "A man is standing in front of a camera. He starts playing a harmonica for the camera. He... rocks back and forth to the music as he goes."\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": '"Un uomo è in piedi davanti a una telecamera. Inizia a suonare un\'armonica per la telecamera. Lui... si dondola avanti e indietro a ritmo di musica."',
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{input_text}... {choice}"\n{target_language}:',
        },
    ],
    "wikihow": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "[header] How to uninstall windows live messenger [title] Open the control panel. [step] Click the start menu, and then click control panel. [substep] On windows 8, you can open the start menu by clicking the start button in the lower-left corner of the screen, pressing the windows logo key on your keyboard, or opening charms and then clicking start."\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": '"[intestazione] Come disinstallare Windows Live Messenger [titolo] Aprire il pannello di controllo. [passaggio] Fare clic sul menu Start e poi su pannello di controllo. [sottopasso] Su Windows 8, è possibile aprire il menu Start facendo clic sul pulsante Start nell\'angolo inferiore sinistro dello schermo, premendo il tasto con il logo di Windows sulla tastiera, o aprendo la barra delle applicazioni e poi cliccando su Start."',
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{text}"\n{target_language}:',
        },
    ],
    "unknown": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Several people are rowing in the ocean water. They... are engaged in a race."\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "\"Diverse persone stanno remando nell'acqua dell'oceano. Loro... sono impegnati in una gara.\"",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{input_text}... {choice}"\n{target_language}:',
        },
    ],
}

PROMPTS = {
    "Italian": ITALIAN_PROMPTS,
}

ITALIAN_REGEXES = {
    "activitynet": [r"(.+?)\.\.\. ?(.+)", r"(.+\.) ?(.+\.)"],
    "wikihow": r"(.+)",
    "unknown": r"(.+?)\.\.\. ?(.+)",
}

REGEXES = {
    "Italian": ITALIAN_REGEXES,
}

WIKIHOW_TAGS = {
    "Italian": {
        "[header]": "[intestazione]",
        "[title]": "[titolo]",
        "[step]": "[passaggio]",
        "[substep]": "[sottopasso]",
        "[substeps]": "[sottopassi]",
    },
}
