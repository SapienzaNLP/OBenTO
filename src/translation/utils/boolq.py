ITALIAN_PROMPTS = {
    "question": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Is windows movie maker part of windows essentials?"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": '"Windows Movie Maker fa parte di Windows Essentials?"',
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{input_text}"\n{target_language}:',
        },
    ],
    "passage": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Windows Movie Maker (formerly known as Windows Live Movie Maker in Windows 7) is a discontinued video editing software by Microsoft. It is a part of Windows Essentials software suite and offers the ability to create and edit videos as well as to publish them on OneDrive, Facebook, Vimeo, YouTube, and Flickr."\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": '"Windows Movie Maker (precedentemente noto come Windows Live Movie Maker in Windows 7) è un software di editing video dismesso da Microsoft. Fa parte della suite software Windows Essentials e offre la possibilità di creare e modificare video e di pubblicarli su OneDrive, Facebook, Vimeo, YouTube e Flickr."',
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{input_text}"\n{target_language}:',
        },
    ],
}

PROMPTS = {
    "Italian": ITALIAN_PROMPTS,
}

ITALIAN_REGEXES = {
    "question": r"(.+)",
    "passage": r"(.+)",
}

REGEXES = {
    "Italian": ITALIAN_REGEXES,
}
