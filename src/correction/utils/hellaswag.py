ITALIAN_PROMPTS = {
    "activitynet": [
        {
            "role": "user",
            "content": 'You are an expert translator. Correct, refine, and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "A man is sitting on a roof. He\n1. is using wrap to wrap a pair of skis.\n2. is ripping level tiles off.\n3. is holding a rubik\'s cube.\n4. starts pulling up roofing on a roof."\n{target_language}: "Un uomo è seduto su un tetto.\nA) sta usando un involucro per avvolgere un paio di sci.\nB) sta strappando le piastrelle del livello.\nC) sta tenendo un cubo di Rubik.\nD) inizia a tirare su il tetto su un tetto."',
        },
        {
            "role": "assistant",
            "content": "\"Un uomo è seduto su un tetto. L'uomo\nA) sta usando un involucro per avvolgere un paio di sci.\nB) sta staccando delle piastrelle.\nC) sta tenendo un cubo di Rubik.\nD) inizia a rimuovere le tegole dal tetto.",
        },
        {
            "role": "user",
            "content": 'You are an expert translator. Correct, refine, and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "{input_text}\n{choices}"\n{target_language}: "{input_text_translation}\n{choice_translations}',
        },
    ],
    "wikihow": [
        {
            "role": "user",
            "content": 'You are an expert translator. Correct, refine, and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "[header] How to do a multicolored french manicure [title] Prepare your nails. [step] It is important to start with clean and unpainted nails. If you have any nail polish on already, remove it with a cotton pad and nail polish remover.\nA) Then, trim your nails if they are broken or uneven. Once you have done this, wash your hands and prepare to paint.\nB) If not, clear nail polish remover might work better. [substeps] Dry polish remover works beautifully; it takes advantage of the dryness that french manicers crave when coloring their nails.\nC) [substeps] If you are worried about the color or the effort it takes, you can always start with one of four natural colors: light pink, dark pink, and light green. [title] Layer on two coats of the pink polish.\nD) Wear an old t-shirt under the nail polish remover. You want to use a base coat so that your nails can absorb the base coat quickly."\n{target_language}: "[intestazione] Come fare una manicure francese multicolore [titolo] Preparare le unghie. [passaggio] È importante iniziare con le unghie pulite e non verniciate. Se avete già un smalto sulle unghie, rimuovetelo con un batuffolo di cotone e un dissolvente per smalto.\nA) Potete poi tagliare le unghie se sono rotte o irregolari. Una volta fatto, lavatevi le mani e preparatevi a dipingere.\nB) In caso contrario, il dissolvente per smalto trasparente potrebbe funzionare meglio. [sottosquadro] Il dissolvente per smalto a secco funziona alla perfezione; sfrutta la secchezza che le manicure francesi amano quando colorano le unghie.\nC) [sottopassi] Se vi preoccupa il colore o il tempo necessario, potete iniziare con uno dei quattro colori naturali: rosa chiaro, rosa scuro e verde chiaro. [titolo] Applicare due strati di smalto rosa.\nD) Indossa una vecchia maglietta sotto il smacchiatore per unghie. È necessario utilizzare un fondo di smalto in modo che le unghie possano assorbire rapidamente il fondo."',
        },
        {
            "role": "assistant",
            "content": '"[intestazione] Come fare una manicure francese multicolore [titolo] Prepara le tue unghie. [step] È importante iniziare con unghie pulite e non smaltate. Se hai già dello smalto sulle unghie, rimuovilo con un dischetto di cotone e solvente per unghie.\nA) Poi, taglia le unghie se sono rotte o irregolari. Una volta fatto questo, lava le mani e preparati a dipingere.\nB) Se no, un solvente per unghie trasparente potrebbe funzionare meglio. [substep] Il solvente per unghie a secco funziona benissimo; sfrutta la secchezza che chi fa la manicure francese desidera quando colora le unghie.\nC) [substep] Se sei preoccupato per il colore o per lo sforzo necessario, puoi sempre iniziare con uno dei quattro colori naturali: rosa chiaro, rosa scuro e verde chiaro. [titolo] Applica due strati di smalto rosa.\nD) Indossa una vecchia t-shirt sotto il solvente per unghie. Vuoi usare una base in modo che le tue unghie possano assorbire rapidamente la base."',
        },
        {
            "role": "user",
            "content": 'You are an expert translator. Correct, refine, and improve the translation from {source_language} to {target_language} without adding or removing information.\n{source_language}: "{input_text}\n{choices}"\n{target_language}: "{input_text_translation}\n{choice_translations}',
        },
    ],
}

PROMPTS = {
    "Italian": ITALIAN_PROMPTS,
}

ITALIAN_REGEXES = {
    "activitynet": r"^(.*?)\n((?:.*\n?)*)",
    "wikihow": r"^(.*?)\n((?:.*\n?)*)",
}

REGEXES = {
    "Italian": ITALIAN_REGEXES,
}
