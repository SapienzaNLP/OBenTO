ITALIAN_PROMPTS = {
    "question": [
        {
            "role": "user",
            "content": 'Correct and improve the following translation from {source_language} to {target_language}. Do not add or remove sentences from the text.\nSource text in {source_language}: "Is windows movie maker part of windows essentials? Windows Movie Maker (formerly known as Windows Live Movie Maker in Windows 7) is a discontinued video editing software by Microsoft. It is a part of Windows Essentials software suite and offers the ability to create and edit videos as well as to publish them on OneDrive, Facebook, Vimeo, YouTube, and Flickr."\nTranslation in {target_language}: "Il Movie Maker fa parte di Windows Essentials? Windows Movie Maker (precedentemente conosciuto come Windows Live Movie Maker in Windows 7) è un software di video dismesso da Microsoft. Fa parte della suite software Windows Essentials e dà la possibilità di creare e modificare video e di pubblicizzarli su OneDrive, Facebook, Vimeo, YouTube e Flickr."',
        },
        {
            "role": "assistant",
            "content": '"Windows Movie Maker fa parte di Windows Essentials? Windows Movie Maker (precedentemente noto come Windows Live Movie Maker in Windows 7) è un programma di editing video dismesso da Microsoft. Fa parte della suite software Windows Essentials e offre la possibilità di creare e modificare video e di pubblicarli su OneDrive, Facebook, Vimeo, YouTube e Flickr."',
        },
        {
            "role": "user",
            "content": 'Correct and improve the following translation from {source_language} to {target_language}. Do not add or remove sentences from the text.\nSource text in {source_language}: "{input_text} {passage}"\nTranslation in {target_language}: "{input_text_translation} {passage_translation}"',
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
