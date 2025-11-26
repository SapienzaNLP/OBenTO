ITALIAN_PROMPTS = {
    "default": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Find a movie similar to Batman, The Mask, The Fugitive, Pretty Woman:\nOptions:\n(A) The Front Page\n(B) Maelstrom\n(C) The Lion King\n(D) Lamerica\nAnswer: (C)"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "Trova un film simile a Batman, The Mask, The Fugitive, Pretty Woman:\nOpzioni:\n(A) The Front Page\n(B) Maelstrom\n(C) Il Re Leone\n(D) Lamerica\nRisposta: (C)",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{question}\nAnswer: {target}"\n{target_language}:',
        },
    ],
    "causal_judgement": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "How would a typical person answer each of the following questions about causation?\nA machine is set up in such a way that it will short circuit if both the black wire and the red wire touch the battery at the same time. The machine will not short circuit if just one of these wires touches the battery. The black wire is designated as the one that is supposed to touch the battery, while the red wire is supposed to remain in some other part of the machine. One day, the black wire and the red wire both end up touching the battery at the same time. There is a short circuit. Did the black wire cause the short circuit?\nOptions:\n- Yes\n- No\nAnswer: No"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "Come risponderebbe una persona tipica a ciascuna delle seguenti domande sulla causalità?\nUna macchina è progettata in modo tale da andare in cortocircuito se sia il filo nero che quello rosso toccano la batteria contemporaneamente. La macchina non andrà in cortocircuito se solo uno di questi fili tocca la batteria. Il filo nero è designato come quello che dovrebbe toccare la batteria, mentre il filo rosso dovrebbe rimanere in un'altra parte della macchina. Un giorno, il filo nero e quello rosso finiscono entrambi a toccare la batteria contemporaneamente. Si verifica un cortocircuito. È stato il filo nero a causare il cortocircuito?\nOpzioni:\n- Sì\n- No\nRisposta: No",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{question}\nAnswer: {target}"\n{target_language}:',
        },
    ],
    "disambiguation_qa": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "In the following sentences, explain the antecedent of the pronoun (which thing the pronoun refers to), or state that it is ambiguous.\nSentence: The patient was referred to the specialist because he had a rare skin condition.\nOptions:\n(A) The patient had a skin condition\n(B) The specialist had a skin condition\n(C) Ambiguous\nAnswer: (A)"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "Nelle seguenti frasi, spiega l'antecedente del pronome (a quale cosa si riferisce il pronome) oppure afferma che è ambiguo.\nFrase: Il paziente è stato indirizzato allo specialista perché soffriva di una rara patologia della pelle.\nOpzioni:\n(A) Il paziente aveva una patologia della pelle\n(B) Lo specialista aveva una patologia della pelle\n(C) Ambiguo\nRisposta: (A)",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{question}\nAnswer: {target}"\n{target_language}:',
        },
    ],
    "geometric_shapes": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "This SVG path element <path d="M 55.57,80.69 L 57.38,65.80 M 57.38,65.80 L 48.90,57.46 M 48.90,57.46 L 45.58,47.78 M 45.58,47.78 L 53.25,36.07 L 66.29,48.90 L 78.69,61.09 L 55.57,80.69"/> draws a\nOptions:\n(A) circle\n(B) heptagon\n(C) hexagon\n(D) kite\n(E) line\n(F) octagon\n(G) pentagon\n(H) rectangle\n(I) sector\n(J) triangle\nAnswer: (B)"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": 'Questo elemento del percorso SVG <path d="M 55.57,80.69 L 57.38,65.80 M 57.38,65.80 L 48.90,57.46 M 48.90,57.46 L 45.58,47.78 M 45.58,47.78 L 53.25,36.07 L 66.29,48.90 L 78.69,61.09 L 55.57,80.69"/> disegna un\nOpzioni:\n(A) cerchio\n(B) ettagono\n(C) esagono\n(D) aquilone\n(E) linea\n(F) ottagono\n(G) pentagono\n(H) rettangolo\n(I) settore\n(J) triangolo\nRisposta: (B)',
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{question}\nAnswer: {target}"\n{target_language}:',
        },
    ],
    "logical_deduction_five_objects": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "The following paragraphs each describe a set of five objects arranged in a fixed order. The statements are logically consistent within each paragraph. On a branch, there are five birds: a quail, an owl, a raven, a falcon, and a robin. The owl is the leftmost. The robin is to the left of the raven. The quail is the rightmost. The raven is the third from the left.\nOptions:\n(A) The quail is the rightmost\n(B) The owl is the rightmost\n(C) The raven is the rightmost\n(D) The falcon is the rightmost\n(E) The robin is the rightmost\nAnswer: (A)"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": 'I paragrafi seguenti descrivono ciascuno un insieme di cinque oggetti disposti in un ordine fisso. Le affermazioni sono logicamente coerenti all\'interno di ogni paragrafo. Su un ramo ci sono cinque uccelli: una quaglia, un gufo, un corvo, un falco e un pettirosso. Il gufo è quello più a sinistra. Il pettirosso è alla sinistra del corvo. La quaglia è quella più a destra. Il corvo è il terzo da sinistra.\nOpzioni:\n(A) La quaglia è quella più a destra\n(B) Il gufo è quello più a destra\n(C) Il corvo è quello più a destra\n(D) Il falco è quello più a destra\n(E) Il pettirosso è quello più a destra\nRisposta: (A)',
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{question}\nAnswer: {target}"\n{target_language}:',
        },
    ],
        "logical_deduction_seven_objects": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "The following paragraphs each describe a set of five objects arranged in a fixed order. The statements are logically consistent within each paragraph. On a branch, there are five birds: a quail, an owl, a raven, a falcon, and a robin. The owl is the leftmost. The robin is to the left of the raven. The quail is the rightmost. The raven is the third from the left.\nOptions:\n(A) The quail is the rightmost\n(B) The owl is the rightmost\n(C) The raven is the rightmost\n(D) The falcon is the rightmost\n(E) The robin is the rightmost\nAnswer: (A)"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": 'I paragrafi seguenti descrivono ciascuno un insieme di cinque oggetti disposti in un ordine fisso. Le affermazioni sono logicamente coerenti all\'interno di ogni paragrafo. Su un ramo ci sono cinque uccelli: una quaglia, un gufo, un corvo, un falco e un pettirosso. Il gufo è quello più a sinistra. Il pettirosso è alla sinistra del corvo. La quaglia è quella più a destra. Il corvo è il terzo da sinistra.\nOpzioni:\n(A) La quaglia è quella più a destra\n(B) Il gufo è quello più a destra\n(C) Il corvo è quello più a destra\n(D) Il falco è quello più a destra\n(E) Il pettirosso è quello più a destra\nRisposta: (A)',
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{question}\nAnswer: {target}"\n{target_language}:',
        },
    ],
    "logical_deduction_three_objects": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "The following paragraphs each describe a set of five objects arranged in a fixed order. The statements are logically consistent within each paragraph. On a branch, there are five birds: a quail, an owl, a raven, a falcon, and a robin. The owl is the leftmost. The robin is to the left of the raven. The quail is the rightmost. The raven is the third from the left.\nOptions:\n(A) The quail is the rightmost\n(B) The owl is the rightmost\n(C) The raven is the rightmost\n(D) The falcon is the rightmost\n(E) The robin is the rightmost\nAnswer: (A)"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": 'I paragrafi seguenti descrivono ciascuno un insieme di cinque oggetti disposti in un ordine fisso. Le affermazioni sono logicamente coerenti all\'interno di ogni paragrafo. Su un ramo ci sono cinque uccelli: una quaglia, un gufo, un corvo, un falco e un pettirosso. Il gufo è quello più a sinistra. Il pettirosso è alla sinistra del corvo. La quaglia è quella più a destra. Il corvo è il terzo da sinistra.\nOpzioni:\n(A) La quaglia è quella più a destra\n(B) Il gufo è quello più a destra\n(C) Il corvo è quello più a destra\n(D) Il falco è quello più a destra\n(E) Il pettirosso è quello più a destra\nRisposta: (A)',
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{question}\nAnswer: {target}"\n{target_language}:',
        },
    ],
    "movie_recommendation": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Find a movie similar to Batman, The Mask, The Fugitive, Pretty Woman:\nOptions:\n(A) The Front Page\n(B) Maelstrom\n(C) The Lion King\n(D) Lamerica\nAnswer: (C)"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "Trova un film simile a Batman, The Mask, The Fugitive, Pretty Woman:\nOpzioni:\n(A) The Front Page\n(B) Maelstrom\n(C) Il Re Leone\n(D) Lamerica\nRisposta: (C)",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{question}\nAnswer: {target}"\n{target_language}:',
        },
    ],
    "navigate": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "If you follow these instructions, do you return to the starting point? Always face forward. Take 1 step backward. Take 9 steps left. Take 2 steps backward. Take 6 steps forward. Take 4 steps forward. Take 4 steps backward. Take 3 steps right.\nOptions:\n- Yes\n- No\nAnswer: No"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "Se segui queste istruzioni, torni al punto di partenza? Guarda sempre in avanti. Fai 1 passo indietro. Fai 9 passi a sinistra. Fai 2 passi indietro. Fai 6 passi in avanti. Fai 4 passi in avanti. Fai 4 passi indietro. Fai 3 passi a destra.\nOpzioni:\n- Sì\n- No\nRisposta: No",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{question}\nAnswer: {target}"\n{target_language}:',
        },
    ],
    "object_counting": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "I have a flute, a piano, a trombone, four stoves, a violin, an accordion, a clarinet, a drum, two lamps, and a trumpet. How many musical instruments do I have?\nAnswer: 8"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "Ho un flauto, un pianoforte, un trombone, quattro fornelli, un violino, una fisarmonica, un clarinetto, un tamburo, due lampade e una tromba. Quanti strumenti musicali ho?\nRisposta: 8",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{question}\nAnswer: {target}"\n{target_language}:',
        },
    ],
    "penguins_in_a_table": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Here is a table where the first line is a header and each subsequent line is a penguin: name, age, height (cm), weight (kg) Louis, 7, 50, 11 Bernard, 5, 80, 13 Vincent, 9, 60, 11 Gwen, 8, 70, 15 For example: the age of Louis is 7, the weight of Gwen is 15 kg, the height of Bernard is 80 cm. We now add a penguin to the table:\nJames, 12, 90, 12\nAnd here is a similar table, but listing giraffes:\nname, age, height (cm), weight (kg)\nJody, 5, 430, 620\nGladys, 10, 420, 590\nMarian, 2, 310, 410\nDonna, 9, 440, 650\nWhich is the oldest penguin?\nOptions:\n(A) Louis\n(B) Bernard\n(C) Vincent\n(D) Gwen\n(E) James\nAnswer: (E)"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "Ecco una tabella in cui la prima riga è un'intestazione e ogni riga successiva è un pinguino: nome, età, altezza (cm), peso (kg) Louis, 7, 50, 11 Bernard, 5, 80, 13 Vincent, 9, 60, 11 Gwen, 8, 70, 15 Ad esempio: l'età di Louis è 7, il peso di Gwen è 15 kg, l'altezza di Bernard è 80 cm. Ora aggiungiamo un pinguino alla tabella:\nJames, 12, 90, 12\nEd ecco una tabella simile, ma con l'elenco delle giraffe:\nnome, età, altezza (cm), peso (kg)\nJody, 5, 430, 620\nGladys, 10, 420, 590\nMarian, 2, 310, 410\nDonna, 9, 440, 650\nQual è il pinguino più vecchio?\nOpzioni:\n(A) Louis\n(B) Bernard\n(C) Vincent\n(D) Gwen\n(E) James\nRisposta: (E)",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{question}\nAnswer: {target}"\n{target_language}:',
        },
    ],
    "reasoning_about_colored_objects": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "On the table, you see several items arranged in a row: a fuchsia teddy bear, a red jug, a gold puzzle, a burgundy bracelet, and a green notebook. How many non-magenta items do you see to the right of the red item?\nOptions:\n(A) zero\n(B) one\n(C) two\n(D) three\n(E) four\n(F) five\n(G) six\nAnswer: (D)"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "Sul tavolo vedi diversi oggetti disposti in fila: un orsacchiotto fucsia, una brocca rossa, un puzzle dorato, un braccialetto bordeaux e un quaderno verde. Quanti oggetti non magenta vedi a destra dell'oggetto rosso?\nOpzioni:\n(A) zero\n(B) uno\n(C) due\n(D) tre\n(E) quattro\n(F) cinque\n(G) sei\nRisposta: (D)",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{question}\nAnswer: {target}"\n{target_language}:',
        },
    ],
    "snarks": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Which statement is sarcastic?\nOptions:\n(A) He\'s a generous person, trying to promote a charity stream that has raised millions to help kids in need\n(B) He\'s a terrible person, trying to promote a charity stream that has raised millions to help kids in need\nAnswer: (B)"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "Quale affermazione è sarcastica?\nOpzioni:\n(A) È una persona generosa, che cerca di promuovere un canale di beneficenza che ha raccolto milioni di dollari per aiutare i bambini bisognosi\n(B) È una persona terribile, che cerca di promuovere un canale di beneficenza che ha raccolto milioni di dollari per aiutare i bambini bisognosi\nRisposta: (B)",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{question}\nAnswer: {target}"\n{target_language}:',
        },
    ],
    "sports_understanding": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Is the following sentence plausible? \"John Carlson scored in the third period.\"\nAnswer: yes"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "La seguente frase è plausibile? \"John Carlson ha segnato nel terzo periodo.\"\nRisposta: sì",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{question}\nAnswer: {target}"\n{target_language}:',
        },
    ],
    "temporal_sequences": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Today, Susan went to the coffee shop. Between what times could they have gone?\nWe know that:\nSusan woke up at 7am.\nLinda saw Susan driving to the water park from 7am to 11am.\nJohn saw Susan buying clothes at the mall from 11am to 12pm.\nJessica saw Susan taking photos near the Eiffel Tower from 12pm to 1pm.\nSteven saw Susan buying lunch at the deli from 1pm to 2pm.\nThomas saw Susan reading at the library from 2pm to 6pm.\nThe coffee shop was closed after 9pm.\nBetween what times could Susan have gone to the coffee shop?\nOptions:\n(A) 6pm to 9pm\n(B) 7am to 11am\n(C) 1pm to 2pm\n(D) 2pm to 6pm\nAnswer: (A)"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "Oggi Susan è andata al bar. In quale orario potrebbero essere andate?\nSappiamo che:\nSusan si è svegliata alle 7:00.\nLinda ha visto Susan guidare fino al parco acquatico dalle 7:00 alle 11:00.\nJohn ha visto Susan comprare vestiti al centro commerciale dalle 11:00 alle 12:00.\nJessica ha visto Susan scattare foto vicino alla Torre Eiffel dalle 12:00 alle 13:00.\nSteven ha visto Susan comprare il pranzo al bar dalle 13:00 alle 14:00.\nThomas ha visto Susan leggere in biblioteca dalle 14:00 alle 18:00.\nIl bar era chiuso dopo le 21:00.\nIn quale orario potrebbe essere andata Susan al bar?\nOpzioni:\n(A) Dalle 18:00 alle 21:00\n(B) Dalle 7:00 alle 11:00\n(C) Dalle 13:00 alle 14:00\n(D) Dalle 14:00 alle 18:00\nRisposta: (A)",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{question}\nAnswer: {target}"\n{target_language}:',
        },
    ],
    "tracking_shuffled_objects_five_objects": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Alice, Bob, Claire, Dave, and Eve are dancers at a square dance. At the start of a song, they each have a partner: Alice is dancing with Patrick, Bob is dancing with Sam, Claire is dancing with Jamie, Dave is dancing with Lola, and Eve is dancing with Melissa.\nThroughout the song, the dancers often trade partners. First, Dave and Eve switch partners. Then, Dave and Alice switch partners. Then, Eve and Alice switch partners. Then, Claire and Bob switch partners. Finally, Dave and Alice switch partners. At the end of the dance, Alice is dancing with\nOptions:\n(A) Patrick\n(B) Sam\n(C) Jamie\n(D) Lola\n(E) Melissa\nAnswer: (A)"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "Alice, Bob, Claire, Dave ed Eve sono ballerini di square dance. All'inizio della canzone, ognuno di loro ha un partner: Alice balla con Patrick, Bob balla con Sam, Claire balla con Jamie, Dave balla con Lola ed Eve balla con Melissa.\nDurante la canzone, i ballerini spesso si scambiano di partner. Prima, Dave ed Eve si scambiano di partner. Poi, Dave e Alice si scambiano di partner. Poi, Eve e Alice si scambiano di partner. Poi, Claire e Bob si scambiano di partner. Infine, Dave e Alice si scambiano di partner. Alla fine del ballo, Alice balla con\nOpzioni:\n(A) Patrick\n(B) Sam\n(C) Jamie\n(D) Lola\n(E) Melissa\nRisposta: (A)",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{question}\nAnswer: {target}"\n{target_language}:',
        },
    ],
    "tracking_shuffled_objects_seven_objects": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Alice, Bob, Claire, Dave, and Eve are dancers at a square dance. At the start of a song, they each have a partner: Alice is dancing with Patrick, Bob is dancing with Sam, Claire is dancing with Jamie, Dave is dancing with Lola, and Eve is dancing with Melissa.\nThroughout the song, the dancers often trade partners. First, Dave and Eve switch partners. Then, Dave and Alice switch partners. Then, Eve and Alice switch partners. Then, Claire and Bob switch partners. Finally, Dave and Alice switch partners. At the end of the dance, Alice is dancing with\nOptions:\n(A) Patrick\n(B) Sam\n(C) Jamie\n(D) Lola\n(E) Melissa\nAnswer: (A)"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "Alice, Bob, Claire, Dave ed Eve sono ballerini di square dance. All'inizio della canzone, ognuno di loro ha un partner: Alice balla con Patrick, Bob balla con Sam, Claire balla con Jamie, Dave balla con Lola ed Eve balla con Melissa.\nDurante la canzone, i ballerini spesso si scambiano di partner. Prima, Dave ed Eve si scambiano di partner. Poi, Dave e Alice si scambiano di partner. Poi, Eve e Alice si scambiano di partner. Poi, Claire e Bob si scambiano di partner. Infine, Dave e Alice si scambiano di partner. Alla fine del ballo, Alice balla con\nOpzioni:\n(A) Patrick\n(B) Sam\n(C) Jamie\n(D) Lola\n(E) Melissa\nRisposta: (A)",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{question}\nAnswer: {target}"\n{target_language}:',
        },
    ],
    "tracking_shuffled_objects_three_objects": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Alice, Bob, Claire, Dave, and Eve are dancers at a square dance. At the start of a song, they each have a partner: Alice is dancing with Patrick, Bob is dancing with Sam, Claire is dancing with Jamie, Dave is dancing with Lola, and Eve is dancing with Melissa.\nThroughout the song, the dancers often trade partners. First, Dave and Eve switch partners. Then, Dave and Alice switch partners. Then, Eve and Alice switch partners. Then, Claire and Bob switch partners. Finally, Dave and Alice switch partners. At the end of the dance, Alice is dancing with\nOptions:\n(A) Patrick\n(B) Sam\n(C) Jamie\n(D) Lola\n(E) Melissa\nAnswer: (A)"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "Alice, Bob, Claire, Dave ed Eve sono ballerini di square dance. All'inizio della canzone, ognuno di loro ha un partner: Alice balla con Patrick, Bob balla con Sam, Claire balla con Jamie, Dave balla con Lola ed Eve balla con Melissa.\nDurante la canzone, i ballerini spesso si scambiano di partner. Prima, Dave ed Eve si scambiano di partner. Poi, Dave e Alice si scambiano di partner. Poi, Eve e Alice si scambiano di partner. Poi, Claire e Bob si scambiano di partner. Infine, Dave e Alice si scambiano di partner. Alla fine del ballo, Alice balla con\nOpzioni:\n(A) Patrick\n(B) Sam\n(C) Jamie\n(D) Lola\n(E) Melissa\nRisposta: (A)",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{question}\nAnswer: {target}"\n{target_language}:',
        },
    ],
    "web_of_lies": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Question: Sherrie tells the truth. Vernell says Sherrie tells the truth. Alexis says Vernell lies. Michaela says Alexis tells the truth. Elanor says Michaela tells the truth. Does Elanor tell the truth?\nAnswer: No"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "Domanda: Sherrie dice la verità. Vernell dice che Sherrie dice la verità. Alexis dice che Vernell mente. Michaela dice che Alexis dice la verità. Elanor dice che Michaela dice la verità. Elanor dice la verità?\nRisposta: No",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{question}\nAnswer: {target}"\n{target_language}:',
        },
    ],
    "word_sorting": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Sort the following words alphabetically: List: vegetate artillery harm fda doris prosody bainite incongruous monkey vivian\nAnswer: artillery bainite doris fda harm incongruous monkey prosody vegetate vivian"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "Ordina le seguenti parole in ordine alfabetico: Elenco: vegetare artiglieria danno fda doris prosodia bainite incongruo scimmia viviana\nRisposta: artiglieria bainite danno doris fda incongruo prosodia scimmia vegetare viviana",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{question}\nAnswer: {target}"\n{target_language}:',
        },
    ],
    "date_understanding": [
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "Today is Christmas Eve of 1937. What is the date tomorrow in MM/DD/YYYY?\nOptions:\n(A) 12/11/1937\n(B) 12/25/1937\n(C) 01/04/1938\n(D) 12/04/1937\n(E) 12/25/2006\n(F) 07/25/1937\nAnswer: (B)"\n{target_language}:',
        },
        {
            "role": "assistant",
            "content": "Oggi è la vigilia di Natale del 1937. Che giorno è domani in formato MM/GG/AAAA?\nOpzioni:\n(A) 12/11/1937\n(B) 12/25/1937\n(C) 01/04/1938\n(D) 12/04/1937\n(E) 12/25/2006\n(F) 07/25/1937\nRisposta: (B)",
        },
        {
            "role": "user",
            "content": 'Translate the following text from {source_language} into {target_language}.\n{source_language}: "{question}\n\nAnswer: {target}"\n{target_language}:',
        },
    ],
}

PROMPTS = {
    "Italian": ITALIAN_PROMPTS,
}

ITALIAN_REGEXES = {
    "default": r"([\s\S]*?)[Rr]ispost[ae]: (.+)",
    "causal_judgement": r"([\s\S]*?)[Rr]ispost[ae]: (.+)",
    "disambiguation_qa": r"([\s\S]*?)[Rr]ispost[ae]: (.+)",
    "geometric_shapes": r"([\s\S]*?)[Rr]ispost[ae]: (.+)",
    "logical_deduction_five_objects": r"([\s\S]*?)[Rr]ispost[ae]: (.+)",
    "logical_deduction_seven_objects": r"([\s\S]*?)[Rr]ispost[ae]: (.+)",
    "logical_deduction_three_objects": r"([\s\S]*?)[Rr]ispost[ae]: (.+)",
    "movie_recommendation": r"([\s\S]*?)[Rr]ispost[ae]: (.+)",
    "navigate": r"([\s\S]*?)[Rr]ispost[ae]: (.+)",
    "object_counting": r"([\s\S]*?)[Rr]ispost[ae]: (.+)",
    "penguins_in_a_table": r"([\s\S]*?)[Rr]ispost[ae]: (.+)",
    "reasoning_about_colored_objects": r"([\s\S]*?)[Rr]ispost[ae]: (.+)",
    "snarks": r"([\s\S]*?)[Rr]ispost[ae]: (.+)",
    "sports_understanding": r"([\s\S]*?)[Rr]ispost[ae]: (.+)",
    "temporal_sequences": r"([\s\S]*?)[Rr]ispost[ae]: (.+)",
    "tracking_shuffled_objects_five_objects": r"([\s\S]*?)[Rr]ispost[ae]: (.+)",
    "tracking_shuffled_objects_seven_objects": r"([\s\S]*?)[Rr]ispost[ae]: (.+)",
    "tracking_shuffled_objects_three_objects": r"([\s\S]*?)[Rr]ispost[ae]: (.+)",
    "web_of_lies": r"([\s\S]*?)[Rr]ispost[ae]: (.+)",
    "word_sorting": r"([\s\S]*?)[Rr]ispost[ae]: (.+)",
    "date_understanding": r"([\s\S]*?)[Rr]ispost[ae]: (.+)",
}

REGEXES = {
    "Italian": ITALIAN_REGEXES,
}
