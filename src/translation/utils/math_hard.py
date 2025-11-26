ITALIAN_PROMPTS = {
    "problem": [
        {
            "role": "user",
            "content": "Translate the following English text to Italian.\nEnglish: 'Convert the point $(0,3)$ in rectangular coordinates to polar coordinates. Enter your answer in the form $(r,\theta),$ where $r > 0$ and $0 \le \theta < 2 \pi.$'.\nItalian: ",
        },
        {
            "role": "assistant",
            "content": 'Converti il punto $(0,3)$ dalle coordinate cartesiane alle coordinate polari. Inserisci la tua risposta nella forma $(r,\theta)$, dove $r > 0$ e $0 \le \theta < 2\pi$.',
        },
        {
            "role": "user",
            "content": 'Translate the following {source_language} text to {target_language}\n{source_language}: {prompt}\n{target_language}:',
        },
    ],
    "solution": [
        {
            "role": "user",
            "content": "Translate the following English text to Italian.\nEnglish: 'We have that $r = \sqrt{0^2 + 3^2} = 3.$ Also, if we draw the line connecting the origin and $(0,3),$ this line makes an angle of $\frac{\pi}{2}$ with the positive $x$-axis.\n[asy]\nunitsize(0.8 cm);\n\ndraw((-0.5,0)--(3.5,0));\ndraw((0,-0.5)--(0,3.5));\ndraw(arc((0,0),3,0,90),red,Arrow(6));\n\ndot((0,3), red);\nlabel(\"$(0,3)$\", (0,3), W);\ndot((3,0), red);\n[/asy]\n\nTherefore, the polar coordinates are $\boxed{\left( 3, \frac{\pi}{2} \right)}.$'.\nItalian: ",
        },
        {
            "role": "assistant",
            "content": 'Abbiamo che ( r = \sqrt{0^2 + 3^2} = 3.) Inoltre, se disegniamo la retta che collega l\'origine con il punto ((0,3),) questa retta forma un angolo di (\frac{\pi}{2}) con l\'asse (x) positivo.\n\n[asy]\nunitsize(0.8 cm);\n\ndraw((-0.5,0)--(3.5,0));\ndraw((0,-0.5)--(0,3.5));\ndraw(arc((0,0),3,0,90),red,Arrow(6));\n\ndot((0,3), red);\nlabel(\"$(0,3)$\", (0,3), W);\ndot((3,0), red);\n[/asy]\n\nPertanto, le coordinate polari sono (\boxed{\left( 3, \frac{\pi}{2} \right)}.)',
        },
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
    "prompt": r"(.+)",
}

REGEXES = {
    "Italian": ITALIAN_REGEXES,
}
